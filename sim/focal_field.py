"""
Stage-1 focal-field calculation for the review (v2, after Codex peer review).

Richards-Wolf vector diffraction of a radially polarised, annular pupil
(aplanatic sqrt(cos) apodisation), after Youngworth & Brown, Opt. Express 7, 77 (2000);
transmission into a planar sapphire surface per angular component after
Torok & Varga, Appl. Opt. 36, 2305 (1997) (focus placed at the interface).

Outputs (../figures and ./results.json):
  1. purity vs inner NA for several pupil amplitude models, vs Table 2 of Li et al. (2022)
  2. focal-plane profiles: radial annulus (air, and transmitted into sapphire), linear annulus, linear full aperture
  3. on-axis |Ez|^2 along z: air (two-sided) and transmitted into sapphire (one-sided, z >= 0)
  4. power-normalised peak fields (exact Hankel-Parseval normalisation, checked against finite integrals)
  5. strong-field parameters (table 3 of the review)
  6. fixed-threshold test and its sensitivity to the two hole diameters
"""
import json
from pathlib import Path

import numpy as np
from scipy.special import j0, j1, jv
from scipy.integrate import trapezoid
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(exist_ok=True)

LAM = 800e-9
K0 = 2 * np.pi / LAM
OMEGA = K0 * 299792458.0
ETA0 = 376.730313668
C0, EPS0 = 299792458.0, 8.8541878128e-12
QE, ME = 1.602176634e-19, 9.1093837015e-31
HBAR = 1.054571817e-34
E_SCHWINGER = ME ** 2 * C0 ** 3 / (QE * HBAR)
N_SAP = 1.76
TAU_FWHM = 100e-15
PEAK_FACTOR = 2 * np.sqrt(np.log(2) / np.pi)          # P_peak = 0.9394 U / tau for a Gaussian pulse

TABLE2_INNER = [0.0, 0.10, 0.20, 0.30, 0.40, 0.50, 0.65, 0.80, 0.90]
TABLE2_095 = [73.4, 73.5, 74.1, 75.6, 77.7, 80.6, 85.7, 91.2, 94.7]
TABLE2_075 = [54.3, 54.6, 55.7, 58.1, 61.8, 66.4, 74.1]


# ---------------------------------------------------------------- pupils
def pupil(kind, th, na_out, beta=1.0):
    x = np.sin(th) / na_out
    if kind == "uniform":
        return np.ones_like(th)
    if kind == "gauss":                 # Gaussian amplitude, filling factor beta
        return np.exp(-(beta * x) ** 2)
    if kind == "lg":                    # LG01-type radial mode
        return beta * x * np.exp(-(beta * x) ** 2)
    if kind == "bessel_gauss":          # Youngworth & Brown Bessel-Gauss
        return np.exp(-(beta * x) ** 2) * j1(2 * beta * x)
    raise ValueError(kind)


def angles(na_in, na_out, m):
    return np.linspace(np.arcsin(na_in), np.arcsin(na_out), m)


def fields(r, z, na_in, na_out, kind="uniform", medium="air", m=1200):
    """E_r, E_z, H_phi for unit pupil amplitude.
    medium='air': no sample.  medium='sapphire': field transmitted through a planar
    air/sapphire interface located at the focal plane, evaluated at depth z >= 0."""
    th = angles(na_in, na_out, m)
    s, c = np.sin(th), np.cos(th)
    w = pupil(kind, th, na_out) * np.sqrt(c) * s          # sqrt(cos) apodisation x Jacobian sin(theta)
    R = np.atleast_1d(r)[:, None]
    Z = np.atleast_1d(z)[:, None]
    if medium == "air":
        ph = np.exp(1j * K0 * Z * c)
        er = trapezoid(w * c * j1(K0 * R * s) * ph, th, axis=1)
        ez = 1j * trapezoid(w * s * j0(K0 * R * s) * ph, th, axis=1)
        hp = trapezoid(w * j1(K0 * R * s) * ph, th, axis=1) / ETA0
        return er, ez, hp
    st = s / N_SAP
    ct = np.sqrt(1 - st ** 2)
    tp = 2 * c / (N_SAP * c + ct)                         # Fresnel p amplitude transmission (E field)
    ph = np.exp(1j * K0 * N_SAP * Z * ct)
    er = trapezoid(w * tp * ct * j1(K0 * R * s) * ph, th, axis=1)
    ez = 1j * trapezoid(w * tp * st * j0(K0 * R * s) * ph, th, axis=1)
    return er, ez, None


def linear_focal_I(r, phi, na_in, na_out, m=1200):
    th = angles(na_in, na_out, m)
    s, c = np.sin(th), np.cos(th)
    ap = np.sqrt(c)
    R = np.atleast_1d(r)[:, None]
    I0 = trapezoid(ap * s * (1 + c) * j0(K0 * R * s), th, axis=1)
    I1 = trapezoid(ap * s * s * j1(K0 * R * s), th, axis=1)
    I2 = trapezoid(ap * s * (1 - c) * jv(2, K0 * R * s), th, axis=1)
    ex = I0 + I2 * np.cos(2 * phi)
    ey = I2 * np.sin(2 * phi)
    ez = -2j * I1 * np.cos(phi)
    return np.abs(ex) ** 2 + np.abs(ey) ** 2 + np.abs(ez) ** 2


def power_parseval(na_in, na_out, kind="uniform", m=4000):
    """Exact focal-plane power for unit pupil amplitude (Hankel Parseval identity):
       P = pi/(eta0 k^2) * integral P(theta)^2 sin(theta) cos(theta) d theta."""
    th = angles(na_in, na_out, m)
    p = pupil(kind, th, na_out)
    return np.pi / (ETA0 * K0 ** 2) * trapezoid(p ** 2 * np.sin(th) * np.cos(th), th)


def half_width(x, y):
    """Distance from x[0] (profile maximum at x[0]) to the first half-maximum crossing."""
    y = y / y[0]
    i = np.argmax(y < 0.5)
    return float(np.interp(0.5, [y[i], y[i - 1]], [x[i], x[i - 1]]))


def main():
    out = {}

    # ---------- 1. purity vs inner NA for several pupils ----------
    r = np.linspace(0, 3 * LAM, 1500)
    pur = {}
    for kind in ("uniform", "gauss", "lg", "bessel_gauss"):
        for na_out, inner in ((0.95, TABLE2_INNER), (0.75, TABLE2_INNER[:7])):
            vals = []
            for nin in inner:
                er, ez, _ = fields(r, 0.0, nin, na_out, kind)
                Iz, Ir = np.abs(ez) ** 2, np.abs(er) ** 2
                vals.append(100 * Iz.max() / (Iz.max() + Ir.max()))
            pur[f"{kind}_{na_out}"] = vals
    out["purity_model_pct"] = {"inner_na": TABLE2_INNER, **pur,
                               "paper_0.95": TABLE2_095, "paper_0.75": TABLE2_075,
                               "note": "pupil amplitude models with beta = 1; paper eqs. (12)-(13) state a Gaussian pupil, beta = 1"}

    fig, ax = plt.subplots(figsize=(5.8, 3.9), dpi=150)
    ax.plot(TABLE2_INNER, TABLE2_095, "o", color="#1f6fb4", label="Li et al. 2022, Table 2 (0.95 NA)")
    ax.plot(TABLE2_INNER, pur["uniform_0.95"], "-", color="#1f6fb4", label="this work, uniform pupil")
    ax.plot(TABLE2_INNER, pur["gauss_0.95"], "--", color="#1f6fb4", label="this work, Gaussian pupil (β = 1)")
    ax.plot(TABLE2_INNER[:7], TABLE2_075, "s", color="#d9822b", label="Table 2 (0.75 NA)")
    ax.plot(TABLE2_INNER[:7], pur["uniform_0.75"], "-", color="#d9822b")
    ax.plot(TABLE2_INNER[:7], pur["gauss_0.75"], "--", color="#d9822b")
    ax.set_xlabel("inner NA of annular pupil")
    ax.set_ylabel("purity  Iz,max/(Iz,max+Ir,max)  [%]")
    ax.legend(fontsize=7, frameon=False)
    ax.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_purity_vs_inner_na.png")
    plt.close(fig)

    # ---------- 2. focal-plane profiles ----------
    r = np.linspace(0, 2.0 * LAM, 2001)
    er, ez, _ = fields(r, 0.0, 0.90, 0.95)
    Iz, Ir = np.abs(ez) ** 2, np.abs(er) ** 2
    ert, ezt, _ = fields(r, 0.0, 0.90, 0.95, medium="sapphire")
    It_z, It_r = np.abs(ezt) ** 2, np.abs(ert) ** 2
    It = It_z + It_r
    lin_ann_x = linear_focal_I(r, 0.0, 0.90, 0.95)
    lin_ann_y = linear_focal_I(r, np.pi / 2, 0.90, 0.95)
    lin_full_x = linear_focal_I(r, 0.0, 0.0, 0.95)
    lin_full_y = linear_focal_I(r, np.pi / 2, 0.0, 0.95)
    ipk = int(np.argmax(It))
    out["focal_plane"] = {
        "air_radial_annulus_Ez2_FWHM_nm": 2 * half_width(r, Iz) * 1e9,
        "air_radial_annulus_totalE2_FWHM_nm": 2 * half_width(r, Iz + Ir) * 1e9,
        "air_Er2_peak_over_Ez2_peak": float(Ir.max() / Iz.max()),
        "air_Er2_peak_radius_nm": float(r[np.argmax(Ir)] * 1e9),
        "linear_annulus_FWHM_x_nm": 2 * half_width(r, lin_ann_x) * 1e9,
        "linear_annulus_FWHM_y_nm": 2 * half_width(r, lin_ann_y) * 1e9,
        "linear_full_FWHM_x_nm": 2 * half_width(r, lin_full_x) * 1e9,
        "linear_full_FWHM_y_nm": 2 * half_width(r, lin_full_y) * 1e9,
        "sapphire_transmitted_totalE2_peak_radius_nm": float(r[ipk] * 1e9),
        "sapphire_transmitted_totalE2_peak_over_axis": float(It[ipk] / It[0]),
        "sapphire_transmitted_Er2_peak_over_Ez2_axis": float(It_r.max() / It_z[0]),
    }
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.7), dpi=150)
    m = Iz.max()
    axs[0].plot(r * 1e9, Iz / m, color="#1f6fb4", lw=2, label="|Ez|², radial annulus 0.90–0.95")
    axs[0].plot(r * 1e9, Ir / m, color="#d9822b", lw=2, label="|Er|², same beam")
    axs[0].plot(r * 1e9, lin_ann_x / lin_ann_x.max(), "k--", lw=1, label="|E|², linear annulus (x cut)")
    axs[0].plot(r * 1e9, lin_full_x / lin_full_x.max(), "k:", lw=1, label="|E|², linear full 0.95 NA (x cut)")
    axs[0].set_title("air, no sample", fontsize=9)
    mt = It[0]
    axs[1].plot(r * 1e9, It_z / mt, color="#1f6fb4", lw=2, label="|Ez|² transmitted")
    axs[1].plot(r * 1e9, It_r / mt, color="#d9822b", lw=2, label="|Er|² transmitted")
    axs[1].plot(r * 1e9, It / mt, color="#7a4fb5", lw=2, label="|E|² total transmitted")
    axs[1].set_title("just inside sapphire (n = 1.76), z = 0⁺", fontsize=9)
    for a in axs:
        a.set_xlim(0, 1600)
        a.set_xlabel("radius [nm]")
        a.grid(alpha=.3)
        a.legend(fontsize=7, frameon=False)
    axs[0].set_ylabel("normalised intensity")
    fig.tight_layout()
    fig.savefig(FIG / "fig2_focal_plane_profiles.png")
    plt.close(fig)

    # ---------- 3. on-axis profiles ----------
    z_air = np.linspace(-40 * LAM, 40 * LAM, 4001)
    _, ez_ax, _ = fields(np.array([0.0]), z_air, 0.90, 0.95, m=1500)
    Ia = np.abs(ez_ax) ** 2
    z_in = np.linspace(0, 40e-6, 4001)
    _, ez_in, _ = fields(np.array([0.0]), z_in, 0.90, 0.95, medium="sapphire", m=1500)
    Ii = np.abs(ez_in) ** 2
    th = angles(0.90, 0.95, 800)
    si, ci = np.sin(th), np.cos(th)
    st = si / N_SAP
    ct = np.sqrt(1 - st ** 2)
    tp = 2 * ci / (N_SAP * ci + ct)
    Tp = (N_SAP * ct / ci) * tp ** 2
    i0 = int(np.argmin(np.abs(z_air)))
    out["axial"] = {
        "air_Ez2_FWHM_um": 2 * half_width(z_air[i0:], Ia[i0:]) * 1e6,
        "sapphire_one_sided_half_depth_um": half_width(z_in, Ii) * 1e6,
        "incidence_deg": [float(np.degrees(th[0])), float(np.degrees(th[-1]))],
        "refracted_deg": [float(np.degrees(np.arcsin(st[0]))), float(np.degrees(np.arcsin(st[-1])))],
        "brewster_deg": float(np.degrees(np.arctan(N_SAP))),
        "Tp_range": [float(Tp.min()), float(Tp.max())],
        "tan_ratio_air": [float(si[0] / ci[0]), float(si[-1] / ci[-1])],
        "tan_ratio_sapphire": [float(st[0] / ct[0]), float(st[-1] / ct[-1])],
    }

    # ---------- 4. exact power normalisation ----------
    P_unit = power_parseval(0.90, 0.95)
    _, ez0, _ = fields(np.array([0.0]), 0.0, 0.90, 0.95, m=4000)
    _, ez0t, _ = fields(np.array([0.0]), 0.0, 0.90, 0.95, medium="sapphire", m=4000)
    ratio = float(abs(ez0[0]) ** 2 / P_unit)            # |Ez(0)|^2 per watt, air
    trans_axis = float(abs(ez0t[0]) / abs(ez0[0]))       # transmitted / incident axial field at the interface
    finite = {}
    for rmax_l in (20, 40, 80):
        rr = np.linspace(0, rmax_l * LAM, rmax_l * 120 + 1)
        er_, ez_, hp_ = fields(rr, 0.0, 0.90, 0.95, m=1500)
        P = trapezoid(0.5 * np.real(er_ * np.conj(hp_)) * 2 * np.pi * rr, rr)
        finite[str(rmax_l)] = float(abs(ez_[0]) ** 2 / P)
        if rmax_l == 80:
            Sz = 0.5 * np.real(er_ * np.conj(hp_))
            cum = np.cumsum(Sz * 2 * np.pi * rr) * (rr[1] - rr[0]) / (P_unit)
            Izr = np.abs(ez_) ** 2
            imin = int(np.argmax((Izr[1:-1] < Izr[:-2]) & (Izr[1:-1] < Izr[2:])) + 1)
            lobe_r, lobe_frac = float(rr[imin]), float(np.interp(rr[imin], rr, cum))
    peaks = []
    for U in (100e-9, 120e-9, 160e-9, 210e-9, 260e-9):
        Ppk = PEAK_FACTOR * U / TAU_FWHM
        Ea = np.sqrt(ratio * Ppk)
        Ei = trans_axis * Ea
        peaks.append({
            "U_nJ": U * 1e9, "P_peak_MW": Ppk / 1e6,
            "Ez_air_V_per_m": Ea, "I_equiv_air_W_cm2": 0.5 * C0 * EPS0 * Ea ** 2 / 1e4,
            "Ez_inside_sapphire_V_per_m": Ei,
        })
    out["power_norm"] = {
        "Ez2_per_W_parseval_exact": ratio,
        "Ez2_per_W_finite_rmax_lambda": finite,
        "transmitted_over_incident_axial_field": trans_axis,
        "main_lobe_radius_nm": lobe_r * 1e9,
        "main_lobe_power_fraction": lobe_frac,
        "peaks": peaks,
        "note": "ideal lossless objective, uniform annular pupil, pulse energy taken as energy at focus; "
                "'I_equiv' = c eps0 |Ez|^2 / 2 characterises the field amplitude (axial Poynting flux is zero on axis)",
    }

    # ---------- 5. strong-field parameters ----------
    Eg, mr = 9.0 * QE, 0.4 * ME
    sf = []
    for pk in peaks:
        Ea, Ei = pk["Ez_air_V_per_m"], pk["Ez_inside_sapphire_V_per_m"]
        sf.append({
            "U_nJ": pk["U_nJ"],
            "quiver_air_nm": QE * Ea / (ME * OMEGA ** 2) * 1e9,
            "Up_air_eV": (QE * Ea) ** 2 / (4 * ME * OMEGA ** 2) / QE,
            "a0_sq_air": (QE * Ea / (ME * OMEGA * C0)) ** 2,
            "E_over_Schwinger": Ea / E_SCHWINGER,
            "keldysh_solid_inside_Eg9_mr0.4": OMEGA * np.sqrt(mr * Eg) / (QE * Ei),
            "photons_per_pulse": pk["U_nJ"] * 1e-9 / (HBAR * OMEGA),
        })
    out["strong_field"] = {"rows": sf, "E_schwinger_V_per_m": E_SCHWINGER,
                           "keldysh_convention": "gamma = omega sqrt(m_r E_g) / (e E), Keldysh 1965 two-band solid model"}

    # ---------- 6. fixed-threshold test ----------
    D100, D160 = 10e-9, 45e-9

    def gauss_inv(d1, d2, u1=100.0, u2=160.0):
        q = (d2 / d1) ** 2
        x = np.log(u2 / u1) / (q - 1)
        w = np.sqrt(d1 ** 2 / (2 * x))
        return u1 / np.exp(x), w * np.sqrt(2 * np.log(2))

    Eth_g, fw_g = gauss_inv(D100, D160)
    fws = [gauss_inv(a, b)[1] for a in np.linspace(5e-9, 15e-9, 41) for b in np.linspace(22.5e-9, 67.5e-9, 41)]
    rr = np.linspace(0, 400e-9, 40001)
    _, ezr, _ = fields(rr, 0.0, 0.90, 0.95)
    I = np.abs(ezr) ** 2
    I /= I[0]
    Ith = float(np.interp(D100 / 2, rr, I))
    D_curve = [(float(U), float(2 * rr[(U / 100) * I >= Ith].max() * 1e9)) for U in np.linspace(100, 260, 33)]
    # illustration: same normalised threshold applied along the transmitted axial profile
    Iin = Ii / Ii[0]
    depth_example = float(z_in[np.argmax(Iin < Ith)] * 1e6)
    out["threshold_test"] = {
        "gaussian_two_point_Eth_nJ": float(Eth_g),
        "gaussian_two_point_FWHM_nm": float(fw_g * 1e9),
        "gaussian_FWHM_range_if_diameters_off_by_50pct_nm": [float(min(fws) * 1e9), float(max(fws) * 1e9)],
        "optical_threshold_rel_to_peak_at_100nJ": Ith,
        "optical_threshold_energy_nJ": 100 * Ith,
        "optical_predicted_D_160nJ_nm": dict(D_curve)[160.0],
        "optical_predicted_D_260nJ_nm": D_curve[-1][1],
        "axial_depth_example_um": depth_example,
        "inside_total_field_note": "transmitted |E|^2 peaks off axis; a fixed local threshold on it would start as a ring",
    }

    fig, ax = plt.subplots(figsize=(5.8, 3.8), dpi=150)
    ax.plot([u for u, _ in D_curve], [d for _, d in D_curve], color="#1f6fb4",
            label="fixed threshold on computed air |Ez|² (calibrated at 100 nJ, 10 nm)")
    Eg_ = np.linspace(Eth_g * 1.0001, 260, 300)
    ax.plot(Eg_, fw_g / np.sqrt(2 * np.log(2)) * np.sqrt(2 * np.log(Eg_ / Eth_g)) * 1e9, color="#d9822b", ls="--",
            label=f"two-point Gaussian inversion (FWHM ≈ {fw_g*1e9:.0f} nm)")
    ax.plot([100, 160], [10, 45], "ko", label="sapphire, Li et al. 2022 (paired values in text)")
    ax.set_xlabel("pulse energy [nJ]")
    ax.set_ylabel("hole diameter [nm]")
    ax.set_ylim(0, 380)
    ax.legend(fontsize=7, frameon=False)
    ax.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(FIG / "fig4_threshold_test.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(5.8, 3.4), dpi=150)
    ax.plot(z_air * 1e6, Ia / Ia.max(), color="#1f6fb4", label="air, no sample (two-sided)")
    ax.plot(z_in * 1e6, Iin, color="#7a4fb5", label="transmitted into sapphire, z ≥ 0")
    ax.axvspan(0.09, 0.7, color="#999", alpha=.35, label="depths shown in paper, 0.09 to >0.7 µm")
    ax.set_xlabel("z along optical axis [µm]")
    ax.set_ylabel("on-axis |Ez|² (normalised)")
    ax.legend(fontsize=7, frameon=False)
    ax.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_axial_profiles.png")
    plt.close(fig)

    (HERE / "results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, default=float), encoding="utf-8")
    print(json.dumps(out, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
