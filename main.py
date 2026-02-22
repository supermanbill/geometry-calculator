import math


def circle_area(radius: float) -> float:
    """計算圓的面積。

    使用公式：A = π * r²

    Args:
        radius: 圓的半徑，單位可為任意長度單位，必須為非負數。

    Returns:
        圓的面積，型別為 float。

    Raises:
        ValueError: 當 radius 小於 0 時拋出。

    Examples:
        >>> circle_area(1)
        3.141592653589793
        >>> circle_area(5)
        78.53981633974483
    """
    # 半徑不可為負數，否則無幾何意義
    if radius < 0:
        raise ValueError("Radius cannot be negative")

    # 套用圓面積公式：π × r²
    return math.pi * radius ** 2


def cone_volume(radius: float, height: float) -> float:
    """計算圓錐體的體積。

    使用公式：V = (1/3) * π * r² * h

    圓錐體積為同底同高圓柱體積的 1/3。

    Args:
        radius: 圓錐底面的半徑，必須為非負數。
        height: 圓錐的高度（頂點到底面的垂直距離），必須為非負數。

    Returns:
        圓錐體的體積，型別為 float。

    Raises:
        ValueError: 當 radius 小於 0 時拋出。
        ValueError: 當 height 小於 0 時拋出。

    Examples:
        >>> cone_volume(3, 6)
        56.548667764616276
        >>> cone_volume(1, 1)
        1.0471975511965976
    """
    # 半徑不可為負數
    if radius < 0:
        raise ValueError("Radius cannot be negative")

    # 高度不可為負數
    if height < 0:
        raise ValueError("Height cannot be negative")

    # 套用圓錐體積公式：(1/3) × π × r² × h
    return (1 / 3) * math.pi * radius ** 2 * height


def cube_volume(side: float) -> float:
    """計算正方體的體積。

    使用公式：V = s³

    正方體的三邊長度相等，體積即邊長的三次方。

    Args:
        side: 正方體的邊長，必須為非負數。

    Returns:
        正方體的體積，型別為 float。
        注意：即使傳入整數，也會回傳 float 以保持型別一致性。

    Raises:
        ValueError: 當 side 小於 0 時拋出。

    Examples:
        >>> cube_volume(3)
        27.0
        >>> cube_volume(2.5)
        15.625
    """
    # 邊長不可為負數
    if side < 0:
        raise ValueError("Side cannot be negative")

    # 套用正方體體積公式：s³，並明確轉為 float 確保回傳型別一致
    return float(side ** 3)


def cuboid_volume(length: float, width: float, height: float) -> float:
    """計算長方體的體積。

    使用公式：V = l * w * h

    長方體的三邊（長、寬、高）可各不相同。
    當三邊相等時，等同於正方體。

    Args:
        length: 長方體的長度，必須為非負數。
        width: 長方體的寬度，必須為非負數。
        height: 長方體的高度，必須為非負數。

    Returns:
        長方體的體積，型別為 float。
        注意：即使傳入整數，也會回傳 float 以保持型別一致性。

    Raises:
        ValueError: 當 length 小於 0 時拋出。
        ValueError: 當 width 小於 0 時拋出。
        ValueError: 當 height 小於 0 時拋出。

    Examples:
        >>> cuboid_volume(3, 4, 5)
        60.0
        >>> cuboid_volume(2.0, 2.0, 2.0)
        8.0
    """
    # 長度不可為負數
    if length < 0:
        raise ValueError("Length cannot be negative")

    # 寬度不可為負數
    if width < 0:
        raise ValueError("Width cannot be negative")

    # 高度不可為負數
    if height < 0:
        raise ValueError("Height cannot be negative")

    # 套用長方體體積公式：l × w × h，並明確轉為 float 確保回傳型別一致
    return float(length * width * height)


def cylinder_volume(radius: float, height: float) -> float:
    """計算圓柱體的體積。

    使用公式：V = π * r² * h

    Args:
        radius: 圓柱底面的半徑，必須為非負數。
        height: 圓柱的高度，必須為非負數。

    Returns:
        圓柱體的體積，型別為 float。

    Raises:
        ValueError: 當 radius 小於 0 時拋出。
        ValueError: 當 height 小於 0 時拋出。

    Examples:
        >>> cylinder_volume(2, 5)
        62.83185307179586
        >>> cylinder_volume(1, 1)
        3.141592653589793
    """
    # 半徑不可為負數
    if radius < 0:
        raise ValueError("Radius cannot be negative")

    # 高度不可為負數
    if height < 0:
        raise ValueError("Height cannot be negative")

    # 套用圓柱體積公式：π × r² × h
    return math.pi * radius ** 2 * height


def ellipse_area(semi_major: float, semi_minor: float) -> float:
    """計算橢圓的面積。

    使用公式：A = π * a * b

    其中 a 為半長軸、b 為半短軸。
    當 a == b 時，橢圓退化為圓形，結果等同於 circle_area(a)。

    Args:
        semi_major: 橢圓的半長軸長度（較長的那條半徑），必須為非負數。
        semi_minor: 橢圓的半短軸長度（較短的那條半徑），必須為非負數。

    Returns:
        橢圓的面積，型別為 float。

    Raises:
        ValueError: 當 semi_major 小於 0 時拋出。
        ValueError: 當 semi_minor 小於 0 時拋出。

    Examples:
        >>> ellipse_area(5, 3)
        47.12388980384689
        >>> ellipse_area(4, 4)  # 退化為圓形，等同 circle_area(4)
        50.26548245743669
    """
    # 半長軸不可為負數
    if semi_major < 0:
        raise ValueError("Semi-major axis cannot be negative")

    # 半短軸不可為負數
    if semi_minor < 0:
        raise ValueError("Semi-minor axis cannot be negative")

    # 套用橢圓面積公式：π × a × b
    return math.pi * semi_major * semi_minor


def regular_hexagon_area(side: float) -> float:
    """計算正六邊形的面積。

    使用公式：A = (3√3 / 2) * s²

    正六邊形由六個等邊三角形組成，每個等邊三角形的邊長即為正六邊形的邊長。

    Args:
        side: 正六邊形的邊長，必須為非負數。

    Returns:
        正六邊形的面積，型別為 float。

    Raises:
        ValueError: 當 side 小於 0 時拋出。

    Examples:
        >>> regular_hexagon_area(1)
        2.598076211353316
        >>> regular_hexagon_area(2)
        10.392304845413264
    """
    # 邊長不可為負數
    if side < 0:
        raise ValueError("Side cannot be negative")

    # 套用正六邊形面積公式：(3√3 / 2) × s²
    return (3 * math.sqrt(3) / 2) * side ** 2


def rectangle_area(length: float, width: float) -> float:
    """計算長方形的面積。

    使用公式：A = l * w

    長方形的長與寬可各不相同。
    當長等於寬時，退化為正方形，結果等同於 square_area(length)。

    Args:
        length: 長方形的長度，必須為非負數。
        width: 長方形的寬度，必須為非負數。

    Returns:
        長方形的面積，型別為 float。
        注意：即使傳入整數，也會回傳 float 以保持型別一致性。

    Raises:
        ValueError: 當 length 小於 0 時拋出。
        ValueError: 當 width 小於 0 時拋出。

    Examples:
        >>> rectangle_area(4, 5)
        20.0
        >>> rectangle_area(3.0, 3.0)  # 退化為正方形
        9.0
    """
    # 長度不可為負數
    if length < 0:
        raise ValueError("Length cannot be negative")

    # 寬度不可為負數
    if width < 0:
        raise ValueError("Width cannot be negative")

    # 套用長方形面積公式：l × w，並明確轉為 float 確保回傳型別一致
    return float(length * width)


def rhombus_area(diagonal1: float, diagonal2: float) -> float:
    """計算菱形的面積。

    使用公式：A = (d1 * d2) / 2

    其中 d1 與 d2 為菱形的兩條對角線長度。
    菱形的兩條對角線互相垂直平分，面積等於兩對角線乘積的一半。
    當兩對角線相等時，菱形退化為正方形，
    結果等同於 square_area(diagonal1 / sqrt(2))。

    Args:
        diagonal1: 菱形的第一條對角線長度，必須為非負數。
        diagonal2: 菱形的第二條對角線長度，必須為非負數。

    Returns:
        菱形的面積，型別為 float。

    Raises:
        ValueError: 當 diagonal1 小於 0 時拋出。
        ValueError: 當 diagonal2 小於 0 時拋出。

    Examples:
        >>> rhombus_area(6, 4)
        12.0
        >>> rhombus_area(10, 8)
        40.0
    """
    # 第一條對角線不可為負數
    if diagonal1 < 0:
        raise ValueError("Diagonal1 cannot be negative")

    # 第二條對角線不可為負數
    if diagonal2 < 0:
        raise ValueError("Diagonal2 cannot be negative")

    # 套用菱形面積公式：(d1 × d2) / 2
    return 0.5 * diagonal1 * diagonal2


def sphere_volume(radius: float) -> float:
    """計算球體的體積。

    使用公式：V = (4/3) * π * r³

    Args:
        radius: 球體的半徑，必須為非負數。

    Returns:
        球體的體積，型別為 float。

    Raises:
        ValueError: 當 radius 小於 0 時拋出。

    Examples:
        >>> sphere_volume(1)
        4.1887902047863905
        >>> sphere_volume(3)
        113.09733552923254
    """
    # 半徑不可為負數，否則無幾何意義
    if radius < 0:
        raise ValueError("Radius cannot be negative")

    # 套用球體積公式：(4/3) × π × r³
    return (4 / 3) * math.pi * radius ** 3


def square_area(side: float) -> float:
    """計算正方形的面積。

    使用公式：A = s²

    正方形四邊等長，面積即邊長的平方。
    當邊長等於半徑時，面積等同於以邊長為半徑的圓面積除以 π。

    Args:
        side: 正方形的邊長，必須為非負數。

    Returns:
        正方形的面積，型別為 float。
        注意：即使傳入整數，也會回傳 float 以保持型別一致性。

    Raises:
        ValueError: 當 side 小於 0 時拋出。

    Examples:
        >>> square_area(3)
        9.0
        >>> square_area(2.5)
        6.25
    """
    # 邊長不可為負數
    if side < 0:
        raise ValueError("Side cannot be negative")

    # 套用正方形面積公式：s²，並明確轉為 float 確保回傳型別一致
    return float(side ** 2)


def trapezoid_area(top: float, bottom: float, height: float) -> float:
    """計算梯形的面積。

    使用公式：A = 0.5 * (a + b) * h

    其中 a 為上底、b 為下底、h 為兩底之間的垂直距離。
    當上底或下底為 0 時，退化為三角形；當上下底相等時，退化為長方形。

    Args:
        top: 梯形的上底長度，必須為非負數。
        bottom: 梯形的下底長度，必須為非負數。
        height: 梯形的高度（上底到下底的垂直距離），必須為非負數。

    Returns:
        梯形的面積，型別為 float。

    Raises:
        ValueError: 當 top 小於 0 時拋出。
        ValueError: 當 bottom 小於 0 時拋出。
        ValueError: 當 height 小於 0 時拋出。

    Examples:
        >>> trapezoid_area(3, 5, 4)
        16.0
        >>> trapezoid_area(0, 6, 4)  # 退化為三角形
        12.0
        >>> trapezoid_area(5, 5, 4)  # 退化為長方形
        20.0
    """
    # 上底不可為負數
    if top < 0:
        raise ValueError("Top cannot be negative")

    # 下底不可為負數
    if bottom < 0:
        raise ValueError("Bottom cannot be negative")

    # 高度不可為負數
    if height < 0:
        raise ValueError("Height cannot be negative")

    # 套用梯形面積公式：(1/2) × (上底 + 下底) × 高
    return 0.5 * (top + bottom) * height


def triangle_area(base: float, height: float) -> float:
    """計算三角形的面積。

    使用公式：A = 0.5 * b * h

    此公式適用於任意三角形，其中 height 為底邊上的垂直高度。

    Args:
        base: 三角形的底邊長度，必須為非負數。
        height: 三角形的高度（底邊到對頂點的垂直距離），必須為非負數。

    Returns:
        三角形的面積，型別為 float。

    Raises:
        ValueError: 當 base 小於 0 時拋出。
        ValueError: 當 height 小於 0 時拋出。

    Examples:
        >>> triangle_area(6, 4)
        12.0
        >>> triangle_area(3, 4)
        6.0
    """
    # 底邊長度不可為負數
    if base < 0:
        raise ValueError("Base cannot be negative")

    # 高度不可為負數
    if height < 0:
        raise ValueError("Height cannot be negative")

    # 套用三角形面積公式：(1/2) × b × h
    return 0.5 * base * height
