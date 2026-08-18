import math

def get_sphere_vmod():

    # Massa [kg]
    m_sphere_kg = 0.01147

    # Raio da esfera [m]
    r_sphere_m = 0.012446 / 2

    # Área de referência [m²]
    Aref_m2 = math.pi * r_sphere_m**2

    # Coeficiente de arrasto
    CD_approx = 0.47

    # Momento de inércia
    J_sphere_kgm2 = 0.4 * m_sphere_kg * r_sphere_m**2

    rho_sl_kgpm3 = 1.20

    Vterm_mps = math.sqrt(
        (2 * m_sphere_kg * 9.81) /
        (rho_sl_kgpm3 * CD_approx * Aref_m2)
    )

    return {
        "m_kg": m_sphere_kg,
        "Jxx_b_kgm2": J_sphere_kgm2,
        "Jyy_b_kgm2": J_sphere_kgm2,
        "Jzz_b_kgm2": J_sphere_kgm2,
        "Jxz_b_kgm2": 0.0,
        "CD_approx": CD_approx,
        "Aref_m2": Aref_m2,
        "Vterm_mps": Vterm_mps
    }


def get_bowling_ball_vmod():

    # Bola de boliche (5.1 kg)

    # Massa [kg]
    m_sphere_kg = 5.1

    # Raio [m]
    r_sphere_m = 0.1085

    # Área de referência [m²]
    Aref_m2 = math.pi * r_sphere_m**2

    # Coeficiente de arrasto
    CD_approx = 0.47

    # Momento de inércia (esfera maciça)
    J_sphere_kgm2 = 0.4 * m_sphere_kg * r_sphere_m**2

    rho_sl_kgpm3 = 1.20

    # Velocidade terminal
    Vterm_mps = math.sqrt(
        (2 * m_sphere_kg * 9.81) /
        (rho_sl_kgpm3 * CD_approx * Aref_m2)
    )

    return {
        "m_kg": m_sphere_kg,
        "Jxx_b_kgm2": J_sphere_kgm2,
        "Jyy_b_kgm2": J_sphere_kgm2,
        "Jzz_b_kgm2": J_sphere_kgm2,
        "Jxz_b_kgm2": 0.0,
        "CD_approx": CD_approx,
        "Aref_m2": Aref_m2,
        "Vterm_mps": Vterm_mps
    }


def get_NASA_sphere_vmod():

    # Case 1 - NASA check cases

    # Massa [kg]
    m_sphere_kg = 14.5939 # 1 slug 

    # Raio [m]
    r_sphere_m = 0.1085 # No data

    # Área de referência [m²]
    Aref_m2 = 0.01824 # 0.1963495 ft^2 

    # Coeficiente de arrasto
    CD_approx = 0.00001

    # Momento de inércia
    J_slugft2 = 3.6
    J_sphere_kgm2 = J_slugft2 * 14.59390294 * 0.09290304

    rho_sl_kgpm3 = 1.20

    # Velocidade terminal
    Vterm_mps = math.sqrt(
        (2 * m_sphere_kg * 9.81) /
        (rho_sl_kgpm3 * CD_approx * Aref_m2)
    )

    return {
        "m_kg": m_sphere_kg,
        "Jxx_b_kgm2": J_sphere_kgm2,
        "Jyy_b_kgm2": J_sphere_kgm2,
        "Jzz_b_kgm2": J_sphere_kgm2,
        "Jxz_b_kgm2": 0.0,
        "CD_approx": CD_approx,
        "Aref_m2": Aref_m2,
        "Vterm_mps": Vterm_mps
    }


def get_NASA_Atmos02_brick_vmod():

    # Case 2 - NASA check cases

    # Massa [kg]
    m_brick_kg = 0.155404754*14.5939 # slug to kg


    # Área de referência [m²]
    Aref_m2 = 0.22222 * 0.092903 # ft^2 to m^2

    # Coeficiente de arrasto
    CD_approx = 0

    # Momento de inércia
    J_xx_brick_kgm2 = 0.001894220 * 14.59390294 * 0.09290304
    J_yy_brick_kgm2 = 0.006211019 * 14.59390294 * 0.09290304
    J_zz_brick_kgm2 = 0.007194665* 14.59390294 * 0.09290304


    return {
        "m_kg": m_brick_kg,
        "Jxx_b_kgm2": J_xx_brick_kgm2,
        "Jyy_b_kgm2": J_yy_brick_kgm2,
        "Jzz_b_kgm2": J_zz_brick_kgm2,
        "Jxz_b_kgm2": 0.0,
        "CD_approx": CD_approx,
        "Aref_m2": Aref_m2,
    }



def get_NASA_Atmos03_brick_vmod():

    # Case 3 - NASA check cases

    # Inches to meters conversion
    in2m = 0.0254

    # Slug to kg conversion
    slug2kg = 14.5939
    kg2slug = 1/slug2kg

    # Feet to meters
    ft2m = 0.304878

    # Massa [kg]
    m_brick_slug = 0.155404754
    m_brick_kg = m_brick_slug*slug2kg


    # Momento de inércia
    J_xx_brick_slugft2 = 0.001894220
    J_xx_brick_kgm2 = slug2kg*(ft2m**2)*J_xx_brick_slugft2 

    J_yy_brick_slugft2 = 0.006211019
    J_yy_brick_kgm2 = slug2kg*(ft2m**2)*J_yy_brick_slugft2

    J_zz_brick_slugft2 = 0.007194665
    J_zz_brick_kgm2 = slug2kg*(ft2m**2)*J_zz_brick_slugft2

    # Dimensions of Brick
    length_brick_m = 8*in2m
    width_brick_m = 4*in2m

    #Reference Area
    Aref_m2 = length_brick_m*width_brick_m

    # Reference wing span
    b_m = 0.33333*ft2m

    # Reference wing cord
    c_m = 0.66667*ft2m

    # Roll damping from roll rate
    Clp = -1

    # Roll damping from yaw rate
    Clr = 0

    # Pitch damping from pitch rate
    Cmq = -1

    # Yaw damping from roll rate
    Cnp = 0

    # Yaw damping from yaw rate
    Cnr = -1


    return {
        "m_kg": m_brick_kg,
        "Jxx_b_kgm2": J_xx_brick_kgm2,
        "Jyy_b_kgm2": J_yy_brick_kgm2,
        "Jzz_b_kgm2": J_zz_brick_kgm2,
        "Jxz_b_kgm2": 0.0,
        "Aref_m2": Aref_m2,
        "Clp"    : Clp, 
        "Clr"    : Clr,
        "Cmq"    : Cmq,
        "Cnp"    : Cnp,
        "Cnr"    : Cnr,
        "b_m"    : b_m,
        "c_m"    : c_m
    }