data = [
    ("Faker", "10", "2", "8"),      
    ("ShowMaker", "15", "0", "10"), 
    ("Chovy", "12", "ba", "5")      
]
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths
def process_player_stats(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in player_stats_list:
        name, kill, death, assist = player_stats
        try:
            kills = int(kill)
            deaths = int(death)
            assists = int(assist)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.2f}")
        except ZeroDivisionError:
            print(f"Tuyên thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

process_player_stats(data)
