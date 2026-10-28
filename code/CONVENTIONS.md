# Normative conventions

These conventions govern the revised code, tests, figures, and manuscript.

## Grid, mass, and variables

- Domain: unit torus, except when a named non-periodic benchmark is deliberately used.
- `x_i=i dx`, `dx=1/M`; `t_j=jh`, `h=1/N` for a unit horizon.
- Every density is a probability density: `nu_i >= 0`, `sum_i nu_i dx=1`.
- `L := C^{-1}` and `partial_t nu = L mathsf_m` in continuous time.
- The discrete `m^j` is timestep-integrated momentum: `L m^j=nu^{j+1}-nu^j`, so `m^j ≈ h mathsf_m(t_{j+1/2})`.

## Action

- `A=(1/2) int_0^1 int |mathsf_m|^2/nu dx dt` and `(1/2)D_C^2=inf A`.
- With `q^j=(nu^{j+1}+nu^j)/2`,
  `J_N=sum_j (1/(2h)) int |m^j|^2/q^j dx`.
- Code must compute `(0.5/h)*sum(m*m/q)*dx`. Reported primal values are `J_N`.

## Fourier operators and terminology

- Modes are `exp(2 pi i kx)`: `partial_x` has symbol `2 pi i k`.
- Wasserstein illustration: `L=partial_x`, inverse symbol `1/(2 pi i k)` off the kernel.
- Diffusive-transport illustration: `L=-partial_xx`, inverse symbol `1/(2 pi k)^2` off the kernel.
- The second case is called the Matthes--Savaré diffusive transport geometry. Its constant-density tangent form scales like homogeneous `H^{-2}`. “H^{-1} metric” is used only with an explicit qualification.

## Kernel gauge

For `m=m_0+c` and positive `q`,
`c_star=-(int m_0/q)/(int 1/q)`.
The unoptimized pinned representative has excess weighted energy
`(int m_0/q)^2/(int 1/q)`, before the factor `1/(2h)`.

## Softmax and convergence

- `nu_i(u)=softmax(u)_i/dx`; logits use a zero-arithmetic-mean gauge when norms are reported.
- Softmax covers only the simplex interior. Boundary minimizers have no finite logit representative: densities and values may converge while mean-free logits diverge.
- Plain L-BFGS is a heuristic unless a cited theorem's assumptions are verified. A theorem for a safeguarded/globalized method must state its precise algorithm and separate interior from boundary solutions.

## Certificates and JKO

- Feasible primal values are upper bounds; derived dual values are lower bounds. Optimizer termination alone is not certification.
- Every certified result records feasibility, upper bound, lower bound, and gap.
- JKO states have unit mass and entropy `E(nu)=int nu log(nu) dx`, with `0 log 0=0`.
- Every JKO formula states explicitly whether its metric penalty is `D_C^2/(2 tau)` and retains all factors of two.

## Claim discipline

- Finite-grid results, continuum theorems, numerical observations, and conjectures are labelled separately.
- Compactness is claimed only in the topology proved. Multiplier order alone does not imply the measure-to-`L∞` inverse estimate used in the original broad Gamma-convergence statement.

