# Movies of the simulations

Each frame has three panels: the density, its $\log_{10}$, and the signed diffusivity $\kappa$
(red: $\kappa>0$, diffusion; blue: $\kappa<0$, anti-diffusion). On a geodesic, frame $j$ is the time slab $j$,
at $t=(j+1/2)/N$, with the midpoint density $q^j=(\nu^j+\nu^{j+1})/2$ and $\kappa^j=m^j/(hq^j)$; the
endpoints $\nu^0$ (dashed) and $\nu^N$ (dotted) are drawn for reference. In a JKO flow, frame $k$ is the
time level $t_k$, with the arrival density $\nu^k$ and $\kappa^k=m^k/(\tau_k\nu^k)$; frame 0 is the initial
density $\nu^0$, without $\kappa$. $\kappa$ is not drawn where the density is below $10^{-10}$ (grey x). All
frames of a movie share their axes; the $\kappa$ axis is $\pm1.05\max|\kappa|$ over the frames, except in the
`_kappa-per-frame` movies, which scale it in each frame. 12 frames per second.

The `_kappa-nonneg` geodesics solve the same problem with the constraint $m^j\ge0$, that is $\kappa\ge0$
(Section A4.9 of the paper): their diffusivity panel is red only, and in each slab $\kappa$ vanishes at the
node where the mean-zero solution $v^j$ of $Lv^j=\nu^{j+1}-\nu^j$ is smallest ($m^j=v^j-\min_iv_i^j$).

The `convex` geodesics join two Gaussians with the same centre, of standard deviations $0.10$ ($\nu^0$) and
$0.20$ ($\nu^N$): $\nu^0$ is smaller than $\nu^N$ in convex order (checked on the grid on the call functions).
They are the diffuse data in reverse order, centred at the centre of the grid.

Made by `code/notebook/make_movies.py` (the run of each new solve is in `runs/`). The still `<name>.png`
shows the middle slab of a geodesic and the frame of the smallest density of a JKO flow.

| movie | run | frames | still |
|---|---|---|---|
| [`geodesic_peaked_M255_N128_DR.mp4`](geodesic_peaked_M255_N128_DR.mp4) | Geodesic, DR, M=255, N=128, peaked: Saved run reached its iteration cap (saved archive geo_peaked_M255_N128.npz); kappa not drawn at 114 nodes | 128 | [geodesic_peaked_M255_N128_DR.png](geodesic_peaked_M255_N128_DR.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_peaked_M511_N256_DR.mp4`](geodesic_peaked_M511_N256_DR.mp4) | Geodesic, DR, M=511, N=256, peaked: Saved run reached its iteration cap (saved archive geo_peaked_M511_N256.npz); kappa not drawn at 242 nodes | 256 | [geodesic_peaked_M511_N256_DR.png](geodesic_peaked_M511_N256_DR.png): slab 129 of 256, t = (j+1/2)/N = 0.5020 |
| [`geodesic_peaked_M1023_N64_DR.mp4`](geodesic_peaked_M1023_N64_DR.mp4) | Geodesic, DR, M=1023, N=64, peaked: Saved run reached its iteration cap (saved archive geo_peaked_M1023_N64.npz); kappa not drawn at 52 nodes | 64 | [geodesic_peaked_M1023_N64_DR.png](geodesic_peaked_M1023_N64_DR.png): slab 33 of 64, t = (j+1/2)/N = 0.5078 |
| [`geodesic_diffuse-periodized_M255_N128_DR.mp4`](geodesic_diffuse-periodized_M255_N128_DR.mp4) | Geodesic, DR, M=255, N=128, diffusep: Saved run reached its iteration cap (saved archive geo_diffusep_M255_N128.npz); kappa not drawn at 84 nodes | 128 | [geodesic_diffuse-periodized_M255_N128_DR.png](geodesic_diffuse-periodized_M255_N128_DR.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`jko_p16_M1024_S384_DR.mp4`](jko_p16_M1024_S384_DR.mp4), [`jko_p16_M1024_S384_DR_kappa-per-frame.mp4`](jko_p16_M1024_S384_DR_kappa-per-frame.mp4) | JKO, DR, M=1024, 384 of 384 steps, p=16: Completed; all per-step iteration counts below the cap (saved archive jko_dr_p16_M1024_S384.npz) | 385 | [jko_p16_M1024_S384_DR.png](jko_p16_M1024_S384_DR.png): step 150 of 384, t = 3.599e-05, tau = 8.55e-07 |
| [`jko_p16_M1024_S48_IPM.mp4`](jko_p16_M1024_S48_IPM.mp4), [`jko_p16_M1024_S48_IPM_kappa-per-frame.mp4`](jko_p16_M1024_S48_IPM_kappa-per-frame.mp4) | JKO, IPM, M=1024, 48 of 48 steps, p=16: Saved 48-step IPM trajectory (saved archive jko_chain_big_M1024.npz) | 49 | [jko_p16_M1024_S48_IPM.png](jko_p16_M1024_S48_IPM.png): step 19 of 48, t = 3.403e-05, tau = 6.06e-06 |
| [`geodesic_peaked_M255_N128_IPM.mp4`](geodesic_peaked_M255_N128_IPM.mp4) | Geodesic, IPM, M=255, N=128, peaked: Solved (saved archive geodesic_peaked_M255_N128_IPM.npz); new solve in 68.3 s | 128 | [geodesic_peaked_M255_N128_IPM.png](geodesic_peaked_M255_N128_IPM.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_box_M255_N128_IPM.mp4`](geodesic_box_M255_N128_IPM.mp4) | Geodesic, IPM, M=255, N=128, creneau: Solved (saved archive geodesic_box_M255_N128_IPM.npz); new solve in 68.8 s | 128 | [geodesic_box_M255_N128_IPM.png](geodesic_box_M255_N128_IPM.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_diffuse_M255_N128_IPM.mp4`](geodesic_diffuse_M255_N128_IPM.mp4) | Geodesic, IPM, M=255, N=128, diffuse: Solved (saved archive geodesic_diffuse_M255_N128_IPM.npz); new solve in 75.1 s | 128 | [geodesic_diffuse_M255_N128_IPM.png](geodesic_diffuse_M255_N128_IPM.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_peaked_M255_N128_IPM_kappa-nonneg.mp4`](geodesic_peaked_M255_N128_IPM_kappa-nonneg.mp4) | Geodesic, IPM, M=255, N=128, peaked, kappa >= 0: AlmostSolved (saved archive geodesic_peaked_M255_N128_IPM_kappa-nonneg.npz); new solve in 100.9 s | 128 | [geodesic_peaked_M255_N128_IPM_kappa-nonneg.png](geodesic_peaked_M255_N128_IPM_kappa-nonneg.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_box_M255_N128_IPM_kappa-nonneg.mp4`](geodesic_box_M255_N128_IPM_kappa-nonneg.mp4) | Geodesic, IPM, M=255, N=128, creneau, kappa >= 0: AlmostSolved (saved archive geodesic_box_M255_N128_IPM_kappa-nonneg.npz); new solve in 118.7 s | 128 | [geodesic_box_M255_N128_IPM_kappa-nonneg.png](geodesic_box_M255_N128_IPM_kappa-nonneg.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_diffuse_M255_N128_IPM_kappa-nonneg.mp4`](geodesic_diffuse_M255_N128_IPM_kappa-nonneg.mp4) | Geodesic, IPM, M=255, N=128, diffuse, kappa >= 0: AlmostSolved (saved archive geodesic_diffuse_M255_N128_IPM_kappa-nonneg.npz); new solve in 121.4 s | 128 | [geodesic_diffuse_M255_N128_IPM_kappa-nonneg.png](geodesic_diffuse_M255_N128_IPM_kappa-nonneg.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_convex_M255_N128_IPM.mp4`](geodesic_convex_M255_N128_IPM.mp4) | Geodesic, IPM, M=255, N=128, convex: Solved (saved archive geodesic_convex_M255_N128_IPM.npz); new solve in 81.7 s | 128 | [geodesic_convex_M255_N128_IPM.png](geodesic_convex_M255_N128_IPM.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`geodesic_convex_M255_N128_IPM_kappa-nonneg.mp4`](geodesic_convex_M255_N128_IPM_kappa-nonneg.mp4) | Geodesic, IPM, M=255, N=128, convex, kappa >= 0: AlmostSolved (saved archive geodesic_convex_M255_N128_IPM_kappa-nonneg.npz); new solve in 72.7 s | 128 | [geodesic_convex_M255_N128_IPM_kappa-nonneg.png](geodesic_convex_M255_N128_IPM_kappa-nonneg.png): slab 65 of 128, t = (j+1/2)/N = 0.5039 |
| [`jko_p2_M512_S96_IPM.mp4`](jko_p2_M512_S96_IPM.mp4), [`jko_p2_M512_S96_IPM_kappa-per-frame.mp4`](jko_p2_M512_S96_IPM_kappa-per-frame.mp4) | JKO, IPM, M=512, 96 of 96 steps, p=2: Completed (saved archive jko_p2_M512_S96_IPM.npz); new solve in 213.9 s | 97 | [jko_p2_M512_S96_IPM.png](jko_p2_M512_S96_IPM.png): step 20 of 96, t = 6.31e-06, tau = 5.83e-07 |
| [`jko_p4_M512_S96_IPM.mp4`](jko_p4_M512_S96_IPM.mp4), [`jko_p4_M512_S96_IPM_kappa-per-frame.mp4`](jko_p4_M512_S96_IPM_kappa-per-frame.mp4) | JKO, IPM, M=512, 96 of 96 steps, p=4: Completed (saved archive jko_p4_M512_S96_IPM.npz); new solve in 240.5 s | 97 | [jko_p4_M512_S96_IPM.png](jko_p4_M512_S96_IPM.png): step 32 of 96, t = 2.02e-05, tau = 1.87e-06 |
| [`jko_p8_M512_S96_IPM.mp4`](jko_p8_M512_S96_IPM.mp4), [`jko_p8_M512_S96_IPM_kappa-per-frame.mp4`](jko_p8_M512_S96_IPM_kappa-per-frame.mp4) | JKO, IPM, M=512, 96 of 96 steps, p=8: Completed (saved archive jko_p8_M512_S96_IPM.npz); new solve in 242.9 s | 97 | [jko_p8_M512_S96_IPM.png](jko_p8_M512_S96_IPM.png): step 36 of 96, t = 2.976e-05, tau = 2.75e-06 |
| [`jko_p16_M512_S96_IPM.mp4`](jko_p16_M512_S96_IPM.mp4), [`jko_p16_M512_S96_IPM_kappa-per-frame.mp4`](jko_p16_M512_S96_IPM_kappa-per-frame.mp4) | JKO, IPM, M=512, 96 of 96 steps, p=16: Completed (saved archive jko_p16_M512_S96_IPM.npz); new solve in 211.8 s | 97 | [jko_p16_M512_S96_IPM.png](jko_p16_M512_S96_IPM.png): step 37 of 96, t = 3.279e-05, tau = 3.03e-06 |

The saved DR geodesics hold the best checkpoint of each run, a simplex projection mixed with the
uniform density with weight $10^{-12}$: their minimum $10^{-12}$ is this weight, not computed vacuum.
Gaps are floating-point duality gaps, not interval certificates.
