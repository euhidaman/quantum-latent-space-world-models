import math
import pytest
import torch
from qiwm_nibi.models import PSC, TT, Independent, Table, anti_oracle, anti_target, normalize
from qiwm_nibi.metrics import doorway_decision, fixture_scores, nll, EPSILONS

# T0.B1-B4 in specification 22 explicitly use float64 absolute 1e-12.
TOL = 1e-12


@pytest.mark.parametrize("arm", ["PSCr-2-1", "TT-2"])
def test_analytic_anti_joint_and_forbidden_mass(arm):
    model = anti_oracle(arm)
    torch.testing.assert_close(model.joint(), anti_target(), atol=TOL, rtol=0)
    assert abs(fixture_scores(model.joint(), anti_target())["forbidden_mass"]) <= TOL
    assert torch.isneginf(model.log_prob(torch.tensor([[0, 0]]))).item()


def test_product_control_and_fixed_doorway_decision():
    target = anti_target()
    product = torch.outer(target.sum(1), target.sum(0))
    assert abs(fixture_scores(product, target)["forbidden_mass"] - 0.5) <= TOL
    assert abs(fixture_scores(product, target)["tv"] - 0.5) <= TOL
    assert doorway_decision(target)["decision"] == "DETOUR"
    assert doorway_decision(product)["decision"] == "SHORTCUT"
    assert doorway_decision(target)["shortcut_loss"] == 4
    assert doorway_decision(product)["shortcut_loss"] == 3


def test_complex_purification_against_independent_dense_construction():
    torch.manual_seed(4)
    model = PSC(d=3, chi=2, kappa=2, dtype=torch.complex128)
    with torch.no_grad():
        model.left.copy_(torch.randn_like(model.left))
        model.right.copy_(torch.randn_like(model.right))
    x = torch.zeros(9, 4, dtype=torch.complex128)
    for i in range(3):
        for j in range(3):
            for a in range(2):
                for b in range(2):
                    x[3 * i + j, 2 * a + b] = sum(model.left[i, a, r] * model.right[r, j, b] for r in range(2))
    rho = x @ x.conj().T
    rho = rho / torch.trace(rho)
    torch.testing.assert_close(model.density(), rho, atol=TOL, rtol=0)
    torch.testing.assert_close(model.joint().flatten(), rho.diag().real, atol=TOL, rtol=0)
    assert torch.linalg.eigvalsh(rho).min() >= -TOL
    assert abs(torch.trace(rho).item() - 1) <= TOL


@pytest.mark.parametrize("constructor", [PSC, TT, Independent, Table])
def test_product_start_and_parameter_counts(constructor):
    model = constructor()
    m = torch.arange(1, 35, dtype=torch.float64).reshape(2, 17)
    m = m / m.sum(1, keepdim=True)
    model.set_product(m)
    torch.testing.assert_close(model.joint(), torch.outer(m[0], m[1]), atol=TOL, rtol=0)
    expected = {PSC: 68, TT: 68, Independent: 32, Table: 288}
    assert model.n_real_params() == expected[constructor]


@pytest.mark.parametrize("arm", ["PSCr-2-1", "TT-2"])
def test_local_likelihood_update_equals_dense_bayes(arm):
    model = anti_oracle(arm)
    w = torch.ones(2, 17, dtype=torch.float64)
    w[0, 0] = 0.2
    w[1, 0] = 0.7
    expected = normalize(model.joint().detach() * torch.outer(w[0], w[1]))
    with torch.no_grad():
        if isinstance(model, PSC):
            model.left.mul_(w[0, :, None, None].sqrt())
            model.right.mul_(w[1, None, :, None].sqrt())
        else:
            model.left.mul_(w[0, :, None].sqrt())
            model.right.mul_(w[1, None, :].sqrt())
    torch.testing.assert_close(model.joint(), expected, atol=TOL, rtol=0)


@pytest.mark.parametrize("constructor", [PSC, TT])
def test_normalization_rescaling_and_zero_rejection(constructor):
    model = constructor(d=3)
    m = torch.full((2, 3), 1 / 3, dtype=torch.float64)
    model.set_product(m)
    before = model.joint().detach().clone()
    with torch.no_grad():
        model.left.mul_(7)
    torch.testing.assert_close(model.joint(), before, atol=TOL, rtol=0)
    with torch.no_grad():
        model.left.zero_()
    with pytest.raises(ValueError, match="normalization"):
        model.joint()


@pytest.mark.parametrize("epsilon", EPSILONS)
def test_documented_uniform_nll_floor_including_zero(epsilon):
    target = anti_target()
    pairs = torch.tensor([[0, 1], [0, 0]])
    expected = -0.5 * (math.log((1 - epsilon) * 0.5 + epsilon / 289) + math.log(epsilon / 289))
    assert abs(nll(target, pairs, epsilon).item() - expected) <= TOL


def test_autograd_of_contraction_matches_dense_graph():
    torch.manual_seed(12)
    model = PSC(d=3, chi=2, kappa=2)
    with torch.no_grad():
        model.left.copy_(torch.randn_like(model.left))
        model.right.copy_(torch.randn_like(model.right))
    loss = -model.joint()[0, 1].log()
    grad = torch.autograd.grad(loss, tuple(model.parameters()))
    x = torch.stack([torch.stack([
        sum(model.left[i, a, r] * model.right[r, j, b] for r in range(2))
        for a in range(2) for b in range(2)]) for i in range(3) for j in range(3)])
    diagonal = (x @ x.T).diag()
    dense_loss = -(diagonal[1] / diagonal.sum()).log()
    reference = torch.autograd.grad(dense_loss, tuple(model.parameters()))
    for got, expected in zip(grad, reference):
        torch.testing.assert_close(got, expected, atol=TOL, rtol=0)


def test_global_complex_phase_does_not_change_probabilities():
    model = anti_oracle("PSCr-2-1").to(dtype=torch.complex128)
    before = model.joint().detach().clone()
    with torch.no_grad():
        model.left.mul_(complex(0, 1))
    torch.testing.assert_close(model.joint(), before, atol=TOL, rtol=0)
