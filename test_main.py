import math
import pytest
from main import (
    circle_area,
    cone_volume,
    cube_volume,
    cuboid_volume,
    cylinder_volume,
    ellipse_area,
    rectangle_area,
    regular_hexagon_area,
    rhombus_area,
    sphere_volume,
    square_area,
    trapezoid_area,
    triangle_area,
)


# =====================
# circle_area tests
# =====================

def test_circle_area_float():
    assert math.isclose(circle_area(0.5), math.pi * 0.25)


def test_circle_area_infinity():
    """傳入 inf 應回傳 inf"""
    assert math.isinf(circle_area(math.inf))


def test_circle_area_int_input():
    """整數輸入應正常運作，等同 float"""
    assert math.isclose(circle_area(3), math.pi * 9)


def test_circle_area_large():
    assert math.isclose(circle_area(1000), math.pi * 1_000_000)


def test_circle_area_nan():
    """傳入 NaN：nan < 0 為 False，函式會直接回傳 NaN"""
    result = circle_area(math.nan)
    assert math.isnan(result)


def test_circle_area_negative():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        circle_area(-1)


def test_circle_area_negative_float():
    """負浮點數也應拋出 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        circle_area(-0.001)


def test_circle_area_negative_infinity():
    """傳入 -inf 應拋出 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        circle_area(-math.inf)


def test_circle_area_negative_large():
    """大負數也應拋出 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        circle_area(-9999)


def test_circle_area_normal():
    assert math.isclose(circle_area(1), math.pi)
    assert math.isclose(circle_area(2), math.pi * 4)
    assert math.isclose(circle_area(5), math.pi * 25)


def test_circle_area_overflow():
    """超出 float 範圍的半徑，結果應為 inf"""
    result = circle_area(1e309)
    assert math.isinf(result)


def test_circle_area_return_type():
    """回傳值必須是 float"""
    assert isinstance(circle_area(3), float)


def test_circle_area_very_large():
    """極大但不溢位的半徑（1e150² = 1e300，仍在 float 範圍內）"""
    result = circle_area(1e150)
    assert math.isfinite(result)


def test_circle_area_very_small():
    """極小半徑（接近 0 但不為 0）"""
    assert math.isclose(circle_area(1e-10), math.pi * 1e-20)


def test_circle_area_zero():
    assert circle_area(0) == 0


# =====================
# cone_volume tests
# =====================

def test_cone_volume_both_negative():
    """radius 先被檢查，應拋出 radius 的 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cone_volume(-1, -1)


def test_cone_volume_both_zero():
    assert cone_volume(0, 0) == 0


def test_cone_volume_float():
    assert math.isclose(cone_volume(0.5, 2.0), (1 / 3) * math.pi * 0.25 * 2.0)


def test_cone_volume_inf_height():
    assert math.isinf(cone_volume(1, math.inf))


def test_cone_volume_inf_radius():
    assert math.isinf(cone_volume(math.inf, 1))


def test_cone_volume_int_input():
    assert math.isclose(cone_volume(3, 4), (1 / 3) * math.pi * 9 * 4)


def test_cone_volume_large():
    assert math.isclose(cone_volume(1000, 1000), (1 / 3) * math.pi * 1e6 * 1000)


def test_cone_volume_nan_height():
    """NaN height 不觸發 < 0，應回傳 NaN"""
    result = cone_volume(1, math.nan)
    assert math.isnan(result)


def test_cone_volume_nan_radius():
    """NaN radius 不觸發 < 0，應回傳 NaN"""
    result = cone_volume(math.nan, 1)
    assert math.isnan(result)


def test_cone_volume_negative_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cone_volume(3, -1)


def test_cone_volume_negative_inf_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cone_volume(1, -math.inf)


def test_cone_volume_negative_inf_radius():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cone_volume(-math.inf, 1)


def test_cone_volume_negative_radius():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cone_volume(-1, 5)


def test_cone_volume_normal():
    assert math.isclose(cone_volume(1, 1), (1 / 3) * math.pi)
    assert math.isclose(cone_volume(2, 3), (1 / 3) * math.pi * 4 * 3)
    assert math.isclose(cone_volume(5, 10), (1 / 3) * math.pi * 25 * 10)


def test_cone_volume_one_third_of_cylinder():
    """相同底面積和高度下，錐體體積應為圓柱的 1/3"""
    assert math.isclose(cone_volume(3, 7), cylinder_volume(3, 7) / 3)


def test_cone_volume_return_type():
    assert isinstance(cone_volume(3, 4), float)


def test_cone_volume_very_small():
    assert math.isclose(
        cone_volume(1e-5, 1e-5), (1 / 3) * math.pi * 1e-10 * 1e-5
    )


def test_cone_volume_zero_height():
    assert cone_volume(3, 0) == 0


def test_cone_volume_zero_radius():
    assert cone_volume(0, 5) == 0


# =====================
# cube_volume tests
# =====================

def test_cube_volume_float():
    assert math.isclose(cube_volume(0.5), 0.125)
    assert math.isclose(cube_volume(1.5), 3.375)


def test_cube_volume_infinity():
    assert math.isinf(cube_volume(math.inf))


def test_cube_volume_int_input():
    assert cube_volume(4) == 64


def test_cube_volume_large():
    assert cube_volume(1000) == 1e9


def test_cube_volume_nan():
    """NaN 不觸發 < 0，應回傳 NaN"""
    result = cube_volume(math.nan)
    assert math.isnan(result)


def test_cube_volume_negative():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        cube_volume(-1)


def test_cube_volume_negative_float():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        cube_volume(-0.001)


def test_cube_volume_negative_infinity():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        cube_volume(-math.inf)


def test_cube_volume_negative_large():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        cube_volume(-9999)


def test_cube_volume_normal():
    assert cube_volume(1) == 1
    assert cube_volume(2) == 8
    assert cube_volume(3) == 27


def test_cube_volume_overflow():
    """超出 float 範圍，結果應為 inf"""
    result = cube_volume(1e309)
    assert math.isinf(result)


def test_cube_volume_return_type():
    assert isinstance(cube_volume(3), float)


def test_cube_volume_very_large():
    """大值但不溢位（1e100³ = 1e300，仍在 float 範圍內）"""
    result = cube_volume(1e100)
    assert math.isfinite(result)


def test_cube_volume_very_small():
    assert math.isclose(cube_volume(1e-10), 1e-30)


def test_cube_volume_zero():
    assert cube_volume(0) == 0


# =======================
# cuboid_volume tests
# =======================

def test_cuboid_volume_all_negative():
    """length 先被檢查，應拋出 length 的 ValueError"""
    with pytest.raises(ValueError, match="Length cannot be negative"):
        cuboid_volume(-1, -2, -3)


def test_cuboid_volume_all_zero():
    assert cuboid_volume(0, 0, 0) == 0


def test_cuboid_volume_asymmetric():
    """三邊不等長"""
    assert math.isclose(cuboid_volume(2, 3, 7), 42)


def test_cuboid_volume_float():
    assert math.isclose(cuboid_volume(1.5, 2.5, 3.0), 11.25)


def test_cuboid_volume_inf_height():
    assert math.isinf(cuboid_volume(1, 1, math.inf))


def test_cuboid_volume_inf_length():
    assert math.isinf(cuboid_volume(math.inf, 1, 1))


def test_cuboid_volume_inf_width():
    assert math.isinf(cuboid_volume(1, math.inf, 1))


def test_cuboid_volume_int_input():
    assert cuboid_volume(3, 4, 5) == 60


def test_cuboid_volume_large():
    assert cuboid_volume(1000, 1000, 1000) == 1e9


def test_cuboid_volume_nan_height():
    result = cuboid_volume(1, 1, math.nan)
    assert math.isnan(result)


def test_cuboid_volume_nan_length():
    result = cuboid_volume(math.nan, 1, 1)
    assert math.isnan(result)


def test_cuboid_volume_nan_width():
    result = cuboid_volume(1, math.nan, 1)
    assert math.isnan(result)


def test_cuboid_volume_negative_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cuboid_volume(1, 2, -3)


def test_cuboid_volume_negative_inf_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cuboid_volume(1, 1, -math.inf)


def test_cuboid_volume_negative_inf_length():
    with pytest.raises(ValueError, match="Length cannot be negative"):
        cuboid_volume(-math.inf, 1, 1)


def test_cuboid_volume_negative_inf_width():
    with pytest.raises(ValueError, match="Width cannot be negative"):
        cuboid_volume(1, -math.inf, 1)


def test_cuboid_volume_negative_length():
    with pytest.raises(ValueError, match="Length cannot be negative"):
        cuboid_volume(-1, 2, 3)


def test_cuboid_volume_negative_width():
    with pytest.raises(ValueError, match="Width cannot be negative"):
        cuboid_volume(1, -2, 3)


def test_cuboid_volume_normal():
    assert cuboid_volume(1, 2, 3) == 6
    assert cuboid_volume(4, 5, 6) == 120
    assert cuboid_volume(10, 10, 10) == 1000


def test_cuboid_volume_return_type():
    assert isinstance(cuboid_volume(2, 3, 4), float)


def test_cuboid_volume_same_as_cube():
    """三邊相等時應與 cube_volume 結果相同"""
    assert math.isclose(cuboid_volume(5, 5, 5), cube_volume(5))


def test_cuboid_volume_very_small():
    assert math.isclose(cuboid_volume(1e-5, 1e-5, 1e-5), 1e-15)


def test_cuboid_volume_zero_height():
    assert cuboid_volume(3, 4, 0) == 0


def test_cuboid_volume_zero_length():
    assert cuboid_volume(0, 3, 4) == 0


def test_cuboid_volume_zero_width():
    assert cuboid_volume(3, 0, 4) == 0


# =========================
# cylinder_volume tests
# =========================

def test_cylinder_volume_both_negative():
    """radius 先被檢查，應拋出 radius 的 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cylinder_volume(-1, -1)


def test_cylinder_volume_both_zero():
    assert cylinder_volume(0, 0) == 0


def test_cylinder_volume_float():
    assert math.isclose(cylinder_volume(0.5, 2.0), math.pi * 0.25 * 2.0)


def test_cylinder_volume_inf_height():
    assert math.isinf(cylinder_volume(1, math.inf))


def test_cylinder_volume_inf_radius():
    assert math.isinf(cylinder_volume(math.inf, 1))


def test_cylinder_volume_int_input():
    assert math.isclose(cylinder_volume(3, 4), math.pi * 9 * 4)


def test_cylinder_volume_large():
    assert math.isclose(cylinder_volume(1000, 1000), math.pi * 1e6 * 1000)


def test_cylinder_volume_nan_height():
    """NaN height 不觸發 < 0，應回傳 NaN"""
    result = cylinder_volume(1, math.nan)
    assert math.isnan(result)


def test_cylinder_volume_nan_radius():
    """NaN radius 不觸發 < 0，應回傳 NaN"""
    result = cylinder_volume(math.nan, 1)
    assert math.isnan(result)


def test_cylinder_volume_negative_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cylinder_volume(3, -1)


def test_cylinder_volume_negative_inf_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        cylinder_volume(1, -math.inf)


def test_cylinder_volume_negative_inf_radius():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cylinder_volume(-math.inf, 1)


def test_cylinder_volume_negative_radius():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        cylinder_volume(-1, 5)


def test_cylinder_volume_normal():
    assert math.isclose(cylinder_volume(1, 1), math.pi)
    assert math.isclose(cylinder_volume(2, 3), math.pi * 4 * 3)
    assert math.isclose(cylinder_volume(5, 10), math.pi * 25 * 10)


def test_cylinder_volume_return_type():
    assert isinstance(cylinder_volume(3, 4), float)


def test_cylinder_volume_very_small():
    assert math.isclose(cylinder_volume(1e-5, 1e-5), math.pi * 1e-10 * 1e-5)


def test_cylinder_volume_zero_height():
    assert cylinder_volume(3, 0) == 0


def test_cylinder_volume_zero_radius():
    assert cylinder_volume(0, 5) == 0


# =======================
# ellipse_area tests
# =======================

def test_ellipse_area_both_negative():
    """semi_major 先被檢查，應拋出 semi_major 的 ValueError"""
    with pytest.raises(ValueError, match="Semi-major axis cannot be negative"):
        ellipse_area(-1, -1)


def test_ellipse_area_both_zero():
    assert ellipse_area(0, 0) == 0


def test_ellipse_area_equal_axes():
    """兩軸相等時退化為圓形，應與 circle_area 結果相同"""
    assert math.isclose(ellipse_area(4, 4), circle_area(4))


def test_ellipse_area_float():
    assert math.isclose(ellipse_area(2.5, 1.5), math.pi * 2.5 * 1.5)


def test_ellipse_area_inf_semi_major():
    assert math.isinf(ellipse_area(math.inf, 1))


def test_ellipse_area_inf_semi_minor():
    assert math.isinf(ellipse_area(1, math.inf))


def test_ellipse_area_int_input():
    assert math.isclose(ellipse_area(6, 4), math.pi * 24)


def test_ellipse_area_large():
    assert math.isclose(ellipse_area(1000, 500), math.pi * 1000 * 500)


def test_ellipse_area_nan_semi_major():
    result = ellipse_area(math.nan, 1)
    assert math.isnan(result)


def test_ellipse_area_nan_semi_minor():
    result = ellipse_area(1, math.nan)
    assert math.isnan(result)


def test_ellipse_area_negative_inf_semi_major():
    with pytest.raises(ValueError, match="Semi-major axis cannot be negative"):
        ellipse_area(-math.inf, 1)


def test_ellipse_area_negative_inf_semi_minor():
    with pytest.raises(ValueError, match="Semi-minor axis cannot be negative"):
        ellipse_area(1, -math.inf)


def test_ellipse_area_negative_semi_major():
    with pytest.raises(ValueError, match="Semi-major axis cannot be negative"):
        ellipse_area(-1, 3)


def test_ellipse_area_negative_semi_minor():
    with pytest.raises(ValueError, match="Semi-minor axis cannot be negative"):
        ellipse_area(5, -1)


def test_ellipse_area_normal():
    assert math.isclose(ellipse_area(5, 3), math.pi * 5 * 3)
    assert math.isclose(ellipse_area(7, 2), math.pi * 7 * 2)
    assert math.isclose(ellipse_area(10, 4), math.pi * 10 * 4)


def test_ellipse_area_overflow():
    """超出 float 範圍，結果應為 inf"""
    result = ellipse_area(1e309, 1)
    assert math.isinf(result)


def test_ellipse_area_return_type():
    assert isinstance(ellipse_area(3, 2), float)


def test_ellipse_area_very_large():
    """大值但不溢位"""
    result = ellipse_area(1e150, 1e150)
    assert math.isfinite(result)


def test_ellipse_area_very_small():
    assert math.isclose(ellipse_area(1e-10, 1e-10), math.pi * 1e-20)


def test_ellipse_area_zero_semi_major():
    """半長軸為 0 時面積應為 0"""
    assert ellipse_area(0, 5) == 0


def test_ellipse_area_zero_semi_minor():
    """半短軸為 0 時面積應為 0"""
    assert ellipse_area(5, 0) == 0


# ==============================
# regular_hexagon_area tests
# ==============================

def test_regular_hexagon_area_float():
    assert math.isclose(
        regular_hexagon_area(0.5), (3 * math.sqrt(3) / 2) * 0.25
    )
    assert math.isclose(
        regular_hexagon_area(1.5), (3 * math.sqrt(3) / 2) * 2.25
    )


def test_regular_hexagon_area_inf():
    assert math.isinf(regular_hexagon_area(math.inf))


def test_regular_hexagon_area_int_input():
    assert math.isclose(regular_hexagon_area(4), (3 * math.sqrt(3) / 2) * 16)


def test_regular_hexagon_area_large():
    assert math.isclose(
        regular_hexagon_area(1000), (3 * math.sqrt(3) / 2) * 1e6
    )


def test_regular_hexagon_area_nan():
    """NaN 不觸發 < 0，應回傳 NaN"""
    result = regular_hexagon_area(math.nan)
    assert math.isnan(result)


def test_regular_hexagon_area_negative():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        regular_hexagon_area(-1)


def test_regular_hexagon_area_negative_float():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        regular_hexagon_area(-0.001)


def test_regular_hexagon_area_negative_inf():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        regular_hexagon_area(-math.inf)


def test_regular_hexagon_area_negative_large():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        regular_hexagon_area(-9999)


def test_regular_hexagon_area_normal():
    assert math.isclose(regular_hexagon_area(1), (3 * math.sqrt(3) / 2))
    assert math.isclose(regular_hexagon_area(2), (3 * math.sqrt(3) / 2) * 4)
    assert math.isclose(regular_hexagon_area(3), (3 * math.sqrt(3) / 2) * 9)


def test_regular_hexagon_area_overflow():
    """超出 float 範圍，結果應為 inf"""
    result = regular_hexagon_area(1e309)
    assert math.isinf(result)


def test_regular_hexagon_area_return_type():
    assert isinstance(regular_hexagon_area(3), float)


def test_regular_hexagon_area_six_triangles():
    """正六邊形由 6 個等邊三角形組成，驗證公式等同 6 個等邊三角形面積之和"""
    s = 4.0
    # 等邊三角形面積 = (√3 / 4) * s²
    equilateral_triangle = (math.sqrt(3) / 4) * s ** 2
    assert math.isclose(regular_hexagon_area(s), 6 * equilateral_triangle)


def test_regular_hexagon_area_very_large():
    """大值但不溢位"""
    result = regular_hexagon_area(1e150)
    assert math.isfinite(result)


def test_regular_hexagon_area_very_small():
    assert math.isclose(
        regular_hexagon_area(1e-10), (3 * math.sqrt(3) / 2) * 1e-20
    )


def test_regular_hexagon_area_zero():
    assert regular_hexagon_area(0) == 0


# =======================
# rectangle_area tests
# =======================

def test_rectangle_area_all_negative():
    """length 先被檢查，應拋出 length 的 ValueError"""
    with pytest.raises(ValueError, match="Length cannot be negative"):
        rectangle_area(-1, -2)


def test_rectangle_area_both_zero():
    assert rectangle_area(0, 0) == 0


def test_rectangle_area_float():
    assert math.isclose(rectangle_area(2.5, 4.0), 10.0)
    assert math.isclose(rectangle_area(1.5, 3.5), 5.25)


def test_rectangle_area_inf_length():
    assert math.isinf(rectangle_area(math.inf, 1))


def test_rectangle_area_inf_width():
    assert math.isinf(rectangle_area(1, math.inf))


def test_rectangle_area_int_input():
    assert rectangle_area(6, 7) == 42.0


def test_rectangle_area_large():
    assert rectangle_area(1000, 2000) == 2_000_000.0


def test_rectangle_area_nan_length():
    result = rectangle_area(math.nan, 1)
    assert math.isnan(result)


def test_rectangle_area_nan_width():
    result = rectangle_area(1, math.nan)
    assert math.isnan(result)


def test_rectangle_area_negative_inf_length():
    with pytest.raises(ValueError, match="Length cannot be negative"):
        rectangle_area(-math.inf, 1)


def test_rectangle_area_negative_inf_width():
    with pytest.raises(ValueError, match="Width cannot be negative"):
        rectangle_area(1, -math.inf)


def test_rectangle_area_negative_length():
    with pytest.raises(ValueError, match="Length cannot be negative"):
        rectangle_area(-1, 5)


def test_rectangle_area_negative_width():
    with pytest.raises(ValueError, match="Width cannot be negative"):
        rectangle_area(4, -1)


def test_rectangle_area_normal():
    assert rectangle_area(3, 4) == 12.0
    assert rectangle_area(5, 10) == 50.0
    assert rectangle_area(7, 8) == 56.0


def test_rectangle_area_return_type():
    assert isinstance(rectangle_area(3, 4), float)


def test_rectangle_area_same_as_square():
    """長寬相等時退化為正方形，應與 square_area 結果相同"""
    assert math.isclose(rectangle_area(6, 6), square_area(6))


def test_rectangle_area_very_small():
    assert math.isclose(rectangle_area(1e-10, 1e-10), 1e-20)


def test_rectangle_area_zero_length():
    assert rectangle_area(0, 5) == 0


def test_rectangle_area_zero_width():
    assert rectangle_area(5, 0) == 0


# =======================
# rhombus_area tests
# =======================

def test_rhombus_area_both_negative():
    """diagonal1 先被檢查，應拋出 diagonal1 的 ValueError"""
    with pytest.raises(ValueError, match="Diagonal1 cannot be negative"):
        rhombus_area(-1, -2)


def test_rhombus_area_both_zero():
    assert rhombus_area(0, 0) == 0


def test_rhombus_area_equal_diagonals():
    """兩對角線相等時，面積應為 d² / 2"""
    assert math.isclose(rhombus_area(6, 6), 18.0)


def test_rhombus_area_float():
    assert math.isclose(rhombus_area(3.5, 2.5), 4.375)


def test_rhombus_area_half_of_rectangle():
    """相同對角線長度的菱形面積應為對應長方形的一半"""
    assert math.isclose(rhombus_area(8, 6), rectangle_area(8, 6) / 2)


def test_rhombus_area_inf_diagonal1():
    assert math.isinf(rhombus_area(math.inf, 1))


def test_rhombus_area_inf_diagonal2():
    assert math.isinf(rhombus_area(1, math.inf))


def test_rhombus_area_int_input():
    assert rhombus_area(6, 4) == 12.0


def test_rhombus_area_large():
    assert math.isclose(rhombus_area(1000, 2000), 1_000_000.0)


def test_rhombus_area_nan_diagonal1():
    result = rhombus_area(math.nan, 1)
    assert math.isnan(result)


def test_rhombus_area_nan_diagonal2():
    result = rhombus_area(1, math.nan)
    assert math.isnan(result)


def test_rhombus_area_negative_diagonal1():
    with pytest.raises(ValueError, match="Diagonal1 cannot be negative"):
        rhombus_area(-1, 5)


def test_rhombus_area_negative_diagonal2():
    with pytest.raises(ValueError, match="Diagonal2 cannot be negative"):
        rhombus_area(5, -1)


def test_rhombus_area_negative_inf_diagonal1():
    with pytest.raises(ValueError, match="Diagonal1 cannot be negative"):
        rhombus_area(-math.inf, 1)


def test_rhombus_area_negative_inf_diagonal2():
    with pytest.raises(ValueError, match="Diagonal2 cannot be negative"):
        rhombus_area(1, -math.inf)


def test_rhombus_area_normal():
    assert rhombus_area(4, 6) == 12.0
    assert rhombus_area(10, 8) == 40.0
    assert rhombus_area(3, 3) == 4.5


def test_rhombus_area_return_type():
    assert isinstance(rhombus_area(4, 6), float)


def test_rhombus_area_very_small():
    assert math.isclose(rhombus_area(1e-10, 1e-10), 0.5e-20)


def test_rhombus_area_zero_diagonal1():
    assert rhombus_area(0, 5) == 0


def test_rhombus_area_zero_diagonal2():
    assert rhombus_area(5, 0) == 0


# =====================
# sphere_volume tests
# =====================

def test_sphere_volume_float():
    assert math.isclose(sphere_volume(0.5), (4 / 3) * math.pi * 0.125)


def test_sphere_volume_infinity():
    """傳入 inf 應回傳 inf"""
    assert math.isinf(sphere_volume(math.inf))


def test_sphere_volume_int_input():
    """整數輸入應正常運作"""
    assert math.isclose(sphere_volume(3), (4 / 3) * math.pi * 27)


def test_sphere_volume_large():
    assert math.isclose(sphere_volume(1000), (4 / 3) * math.pi * 1e9)


def test_sphere_volume_nan():
    """NaN 不觸發 < 0 檢查，應回傳 NaN"""
    result = sphere_volume(math.nan)
    assert math.isnan(result)


def test_sphere_volume_negative():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        sphere_volume(-1)


def test_sphere_volume_negative_float():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        sphere_volume(-0.001)


def test_sphere_volume_negative_infinity():
    """傳入 -inf 應拋出 ValueError"""
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        sphere_volume(-math.inf)


def test_sphere_volume_negative_large():
    with pytest.raises(ValueError, match="Radius cannot be negative"):
        sphere_volume(-9999)


def test_sphere_volume_normal():
    assert math.isclose(sphere_volume(1), (4 / 3) * math.pi)
    assert math.isclose(sphere_volume(2), (4 / 3) * math.pi * 8)
    assert math.isclose(sphere_volume(3), (4 / 3) * math.pi * 27)


def test_sphere_volume_overflow():
    """超出 float 範圍，結果應為 inf"""
    result = sphere_volume(1e309)
    assert math.isinf(result)


def test_sphere_volume_return_type():
    """回傳值必須是 float"""
    assert isinstance(sphere_volume(3), float)


def test_sphere_volume_very_large():
    """大值但不溢位（1e100³ = 1e300，仍在 float 範圍內）"""
    result = sphere_volume(1e100)
    assert math.isfinite(result)


def test_sphere_volume_very_small():
    """極小半徑精度確認"""
    assert math.isclose(sphere_volume(1e-10), (4 / 3) * math.pi * 1e-30)


def test_sphere_volume_zero():
    assert sphere_volume(0) == 0


# =======================
# square_area tests
# =======================

def test_square_area_float():
    assert math.isclose(square_area(0.5), 0.25)
    assert math.isclose(square_area(1.5), 2.25)


def test_square_area_infinity():
    assert math.isinf(square_area(math.inf))


def test_square_area_int_input():
    assert square_area(4) == 16.0


def test_square_area_large():
    assert square_area(1000) == 1_000_000.0


def test_square_area_nan():
    """NaN 不觸發 < 0，應回傳 NaN"""
    result = square_area(math.nan)
    assert math.isnan(result)


def test_square_area_negative():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        square_area(-1)


def test_square_area_negative_float():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        square_area(-0.001)


def test_square_area_negative_infinity():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        square_area(-math.inf)


def test_square_area_negative_large():
    with pytest.raises(ValueError, match="Side cannot be negative"):
        square_area(-9999)


def test_square_area_normal():
    assert square_area(1) == 1.0
    assert square_area(2) == 4.0
    assert square_area(3) == 9.0


def test_square_area_overflow():
    """超出 float 範圍，結果應為 inf"""
    result = square_area(1e309)
    assert math.isinf(result)


def test_square_area_return_type():
    assert isinstance(square_area(3), float)


def test_square_area_same_as_cuboid_face():
    """正方形面積應等於以邊長為長寬、高為 1 之長方體體積"""
    assert math.isclose(square_area(5), cuboid_volume(5, 5, 1))


def test_square_area_same_as_cube_face():
    """正方形面積應等於相同邊長正方體的一個面"""
    assert math.isclose(square_area(4), cube_volume(4) ** (2 / 3))


def test_square_area_very_large():
    """大值但不溢位（1e150² = 1e300，仍在 float 範圍內）"""
    result = square_area(1e150)
    assert math.isfinite(result)


def test_square_area_very_small():
    assert math.isclose(square_area(1e-10), 1e-20)


def test_square_area_zero():
    assert square_area(0) == 0


# =======================
# trapezoid_area tests
# =======================

def test_trapezoid_area_all_negative():
    """top 先被檢查，應拋出 top 的 ValueError"""
    with pytest.raises(ValueError, match="Top cannot be negative"):
        trapezoid_area(-1, -2, -3)


def test_trapezoid_area_all_zero():
    assert trapezoid_area(0, 0, 0) == 0


def test_trapezoid_area_equal_sides():
    """上下底相等時退化為長方形"""
    assert math.isclose(trapezoid_area(5, 5, 4), 5 * 4)


def test_trapezoid_area_float():
    assert math.isclose(trapezoid_area(1.5, 3.5, 2.0), 5.0)


def test_trapezoid_area_inf_bottom():
    assert math.isinf(trapezoid_area(1, math.inf, 1))


def test_trapezoid_area_inf_height():
    assert math.isinf(trapezoid_area(1, 1, math.inf))


def test_trapezoid_area_inf_top():
    assert math.isinf(trapezoid_area(math.inf, 1, 1))


def test_trapezoid_area_int_input():
    assert trapezoid_area(4, 6, 3) == 15.0


def test_trapezoid_area_large():
    assert math.isclose(trapezoid_area(1000, 2000, 500), 750000.0)


def test_trapezoid_area_nan_bottom():
    result = trapezoid_area(1, math.nan, 1)
    assert math.isnan(result)


def test_trapezoid_area_nan_height():
    result = trapezoid_area(1, 1, math.nan)
    assert math.isnan(result)


def test_trapezoid_area_nan_top():
    result = trapezoid_area(math.nan, 1, 1)
    assert math.isnan(result)


def test_trapezoid_area_negative_bottom():
    with pytest.raises(ValueError, match="Bottom cannot be negative"):
        trapezoid_area(3, -5, 4)


def test_trapezoid_area_negative_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        trapezoid_area(3, 5, -4)


def test_trapezoid_area_negative_inf_bottom():
    with pytest.raises(ValueError, match="Bottom cannot be negative"):
        trapezoid_area(1, -math.inf, 1)


def test_trapezoid_area_negative_inf_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        trapezoid_area(1, 1, -math.inf)


def test_trapezoid_area_negative_inf_top():
    with pytest.raises(ValueError, match="Top cannot be negative"):
        trapezoid_area(-math.inf, 1, 1)


def test_trapezoid_area_negative_top():
    with pytest.raises(ValueError, match="Top cannot be negative"):
        trapezoid_area(-1, 5, 4)


def test_trapezoid_area_normal():
    assert trapezoid_area(3, 5, 4) == 16.0
    assert trapezoid_area(6, 8, 5) == 35.0
    assert trapezoid_area(1, 9, 2) == 10.0


def test_trapezoid_area_return_type():
    assert isinstance(trapezoid_area(3, 5, 4), float)


def test_trapezoid_area_very_small():
    assert math.isclose(trapezoid_area(1e-10, 1e-10, 1e-10), 1e-20)


def test_trapezoid_area_zero_bottom():
    """下底為 0 時退化為三角形"""
    assert math.isclose(trapezoid_area(6, 0, 4), triangle_area(6, 4))


def test_trapezoid_area_zero_height():
    assert trapezoid_area(3, 5, 0) == 0


def test_trapezoid_area_zero_top():
    """上底為 0 時退化為三角形"""
    assert math.isclose(trapezoid_area(0, 6, 4), triangle_area(6, 4))


# =======================
# triangle_area tests
# =======================

def test_triangle_area_both_negative():
    """base 先被檢查，應拋出 base 的 ValueError"""
    with pytest.raises(ValueError, match="Base cannot be negative"):
        triangle_area(-1, -1)


def test_triangle_area_both_zero():
    assert triangle_area(0, 0) == 0


def test_triangle_area_equilateral():
    """等邊三角形：底 = a，高 = (√3 / 2) * a"""
    a = 6.0
    h = math.sqrt(3) / 2 * a
    assert math.isclose(triangle_area(a, h), (math.sqrt(3) / 4) * a ** 2)


def test_triangle_area_float():
    assert math.isclose(triangle_area(3.0, 4.0), 6.0)
    assert math.isclose(triangle_area(2.5, 1.5), 1.875)


def test_triangle_area_half_of_rectangle():
    """三角形面積應為相同底高長方形的一半"""
    assert math.isclose(triangle_area(7, 9), cuboid_volume(7, 9, 1) / 2)


def test_triangle_area_inf_base():
    assert math.isinf(triangle_area(math.inf, 1))


def test_triangle_area_inf_height():
    assert math.isinf(triangle_area(1, math.inf))


def test_triangle_area_int_input():
    assert triangle_area(6, 8) == 24.0


def test_triangle_area_large():
    assert math.isclose(triangle_area(1000, 1000), 500000.0)


def test_triangle_area_nan_base():
    result = triangle_area(math.nan, 1)
    assert math.isnan(result)


def test_triangle_area_nan_height():
    result = triangle_area(1, math.nan)
    assert math.isnan(result)


def test_triangle_area_negative_base():
    with pytest.raises(ValueError, match="Base cannot be negative"):
        triangle_area(-1, 5)


def test_triangle_area_negative_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        triangle_area(5, -1)


def test_triangle_area_negative_inf_base():
    with pytest.raises(ValueError, match="Base cannot be negative"):
        triangle_area(-math.inf, 1)


def test_triangle_area_negative_inf_height():
    with pytest.raises(ValueError, match="Height cannot be negative"):
        triangle_area(1, -math.inf)


def test_triangle_area_normal():
    assert triangle_area(2, 4) == 4.0
    assert triangle_area(6, 3) == 9.0
    assert triangle_area(10, 5) == 25.0


def test_triangle_area_return_type():
    assert isinstance(triangle_area(3, 4), float)


def test_triangle_area_right_triangle():
    """直角三角形：底 = 3，高 = 4，面積 = 6"""
    assert math.isclose(triangle_area(3, 4), 6.0)


def test_triangle_area_very_small():
    assert math.isclose(triangle_area(1e-10, 1e-10), 0.5e-20)


def test_triangle_area_zero_base():
    assert triangle_area(0, 5) == 0


def test_triangle_area_zero_height():
    assert triangle_area(5, 0) == 0
