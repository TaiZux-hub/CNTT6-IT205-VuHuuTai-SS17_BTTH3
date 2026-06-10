import itertools

teams_list = []
match_schedule = []

def input_teams():
    """Nhập danh sách đội tuyển."""

    global teams_list

    print("--- NHẬP DANH SÁCH ---")

    teams = input(
        "Nhập các đội (cách nhau bởi dấu phẩy): "
    )

    teams = [
        team.strip().upper()
        for team in teams.split(",")
        if team.strip() != ""
    ]

    unique_teams = []

    for team in teams:
        if team not in unique_teams:
            unique_teams.append(team)

    teams_list = unique_teams

    print(
        f"Đã ghi nhận {len(teams_list)} đội: "
        f"{teams_list}"
    )

def generate_schedule():
    """Tạo lịch thi đấu."""

    global match_schedule

    if len(teams_list) < 2:
        print(
            "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."
        )
        return

    matches = itertools.combinations(
        teams_list,
        2
    )

    match_schedule = [
        f"{team1} vs {team2}"
        for team1, team2 in matches
    ]

    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    stt = 1

    for match in match_schedule:
        print(f"{stt}. {match}")
        stt += 1

    print(
        f"Tổng số trận đấu: "
        f"{len(match_schedule)} trận."
    )

    return match_schedule

def generate_match_ids():
    """Sinh mã trận đấu tự động."""

    if len(match_schedule) == 0:
        print(
            "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."
        )
        return

    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    stt = 1

    for match in match_schedule:
        teams = match.split(" vs ")

        team1 = f"{teams[0][0:3]:X<3}"
        team2 = f"{teams[1][0:3]:X<3}"

        match_id = (
            f"M{stt:02d}-{team1}-{team2}"
        )

        print(
            f"Trận {stt} ({match}) -> "
            f"ID: {match_id}"
        )

        stt += 1

while True:
    print("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
""")

    choice = input(
        "Chọn chức năng (1-4): "
    )

    match choice:
        case "1":
            input_teams()

        case "2":
            generate_schedule()

        case "3":
            generate_match_ids()

        case "4":
            print(
                "Đóng hệ thống thành công!"
            )
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1-4!"
            )