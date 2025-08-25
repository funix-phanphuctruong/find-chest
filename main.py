import random
import time
import json
import os

# =============================================================================
# DATABASEDATA & CONFIGURATION
# =============================================================================

LEADERBOARD_FILE = "leaderboard.json"

# Câu hỏi dễ (1 điểm)
easy_questions = [
    {
        "question": "Thủ đô của Việt Nam là gì?",
        "options": ["A. Hồ Chí Minh", "B. Hà Nội", "C. Đà Nẵng", "D. Cần Thơ"],
        "answer": "B",
        "category": "Địa lý",
        "reward": "🗺️ Bản đồ Việt Nam",
        "hint": "Đây là nơi có Hồ Gươm nổi tiếng"
    },
    {
        "question": "2 + 3 = ?",
        "options": ["A. 4", "B. 5", "C. 6", "D. 7"],
        "answer": "B",
        "category": "Toán học",
        "reward": "🧮 Máy tính mini",
        "hint": "Đây là phép cộng cơ bản nhất"
    },
    {
        "question": "Con vật nào kêu 'gâu gâu'?",
        "options": ["A. Mèo", "B. Chó", "C. Heo", "D. Gà"],
        "answer": "B",
        "category": "Tự nhiên",
        "reward": "🐕 Xương cho chó",
        "hint": "Người bạn trung thành nhất của con người"
    },
    {
        "question": "Mặt trời mọc ở hướng nào?",
        "options": ["A. Tây", "B. Nam", "C. Đông", "D. Bắc"],
        "answer": "C",
        "category": "Tự nhiên",
        "reward": "🌅 La bàn vàng",
        "hint": "Ngược lại với hướng lặn"
    },
    {
        "question": "Một năm có bao nhiêu tháng?",
        "options": ["A. 10", "B. 11", "C. 12", "D. 13"],
        "answer": "C",
        "category": "Thời gian",
        "reward": "📅 Lịch may mắn",
        "hint": "Số tháng bằng số cung hoàng đạo"
    }
]

# Câu hỏi trung bình (2 điểm)
medium_questions = [
    {
        "question": "Ai là tác giả của 'Truyện Kiều'?",
        "options": ["A. Nguyễn Du", "B. Hồ Xuân Hương", "C. Nguyễn Bỉnh Khiêm", "D. Nguyễn Trãi"],
        "answer": "A",
        "category": "Văn học",
        "reward": "📚 Truyện Kiều cổ",
        "hint": "Ông được mệnh danh là 'Đại thi hào dân tộc'"
    },
    {
        "question": "Python được tạo ra bởi ai?",
        "options": ["A. Guido van Rossum", "B. James Gosling", "C. Bjarne Stroustrup", "D. Dennis Ritchie"],
        "answer": "A",
        "category": "Công nghệ",
        "reward": "💻 Laptop lập trình",
        "hint": "Tên của ông có 'van' ở giữa"
    },
    {
        "question": "Núi cao nhất thế giới là gì?",
        "options": ["A. K2", "B. Everest", "C. Kilimanjaro", "D. Fuji"],
        "answer": "B",
        "category": "Địa lý",
        "reward": "⛰️ Pickaxe kim cương",
        "hint": "Tên núi này cũng là tên một bộ phim nổi tiếng"
    },
    {
        "question": "15 x 8 = ?",
        "options": ["A. 110", "B. 120", "C. 130", "D. 140"],
        "answer": "B",
        "category": "Toán học",
        "reward": "🔢 Máy tính khoa học",
        "hint": "15 x 8 = 15 x (10 - 2) = 150 - 30"
    },
    {
        "question": "Hành tinh nào có nhiều vệ tinh nhất?",
        "options": ["A. Sao Mộc", "B. Sao Thổ", "C. Sao Thiên Vương", "D. Sao Hải Vương"],
        "answer": "B",
        "category": "Thiên văn",
        "reward": "🪐 Kính thiên văn",
        "hint": "Hành tinh này có vành đai nổi tiếng"
    }
]

# Câu hỏi khó (3 điểm)
hard_questions = [
    {
        "question": "Ai phát minh ra thuyết tương đối?",
        "options": ["A. Isaac Newton", "B. Albert Einstein", "C. Nikola Tesla", "D. Stephen Hawking"],
        "answer": "B",
        "category": "Khoa học",
        "reward": "🧪 Máy thời gian mini",
        "hint": "E = mc²"
    },
    {
        "question": "Photosynthesis tạo ra chất nào?",
        "options": ["A. CO2", "B. H2O", "C. O2", "D. N2"],
        "answer": "C",
        "category": "Sinh học",
        "reward": "🌱 Hạt giống thần kỳ",
        "hint": "Chất này cần thiết cho sự sống"
    },
    {
        "question": "Thủ đô của Australia là gì?",
        "options": ["A. Sydney", "B. Melbourne", "C. Canberra", "D. Perth"],
        "answer": "C",
        "category": "Địa lý",
        "reward": "🏛️ Mô hình quốc hội Úc",
        "hint": "Không phải là thành phố lớn nhất"
    },
    {
        "question": "√144 = ?",
        "options": ["A. 11", "B. 12", "C. 13", "D. 14"],
        "answer": "B",
        "category": "Toán học",
        "reward": "🔮 Orb toán học",
        "hint": "12 x 12 = ?"
    },
    {
        "question": "DNA viết tắt của cụm từ nào?",
        "options": ["A. Deoxyribonucleic Acid", "B. Deoxyribose Nucleic Acid", "C. Deoxy Nucleic Acid", "D. Deoxyribonuclear Acid"],
        "answer": "A",
        "category": "Sinh học",
        "reward": "🧬 Mô hình DNA",
        "hint": "Axit chứa thông tin di truyền"
    }
]

# Vật phẩm đặc biệt
special_items = {
    "🛡️ Bùa hộ mệnh": {"price": 3, "description": "Miễn 1 lần sai", "quantity": 0},
    "🔍 Kính lúp thông minh": {"price": 2, "description": "Gợi ý cho câu hỏi", "quantity": 0},
    "⏰ Đồng hồ thời gian": {"price": 4, "description": "+10 giây cho câu hỏi", "quantity": 0},
    "🎯 Mũi tên may mắn": {"price": 5, "description": "Loại bỏ 2 đáp án sai", "quantity": 0}
}

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def load_leaderboard():
    """Tải bảng xếp hạng từ file"""
    try:
        with open(LEADERBOARD_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_leaderboard(leaderboard):
    """Lưu bảng xếp hạng vào file"""
    try:
        with open(LEADERBOARD_FILE, 'w', encoding='utf-8') as f:
            json.dump(leaderboard, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"❗ Không thể lưu bảng xếp hạng: {e}")

def clear_screen():
    """Xóa màn hình"""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_header():
    """Hiển thị header của game"""
    print("🎮" + "="*60 + "🎮")
    print("     🌟 TRÒ CHƠI HỎI ĐÁP SIÊU NÂNG CẤP 2024 🌟")
    print("🎮" + "="*60 + "🎮")

def countdown_timer(seconds):
    """Đếm ngược thời gian"""
    for i in range(seconds, 0, -1):
        print(f"\r⏳ Thời gian còn lại: {i} giây", end="", flush=True)
        time.sleep(1)
    print("\r⏰ Hết thời gian!                    ")

def display_status(score, wrong_answers, inventory, special_inventory, coins):
    """Hiển thị trạng thái game nâng cao"""
    print("\n📊 TRẠNG THÁI GAME:")
    print("─" * 50)
    print(f"🏆 Điểm số: {score}/10")
    print(f"❌ Lỗi: {wrong_answers}/3")
    print(f"💰 Xu: {coins}")
    print(f"🎒 Kho đồ thường: {', '.join(inventory) if inventory else 'Trống'}")

    special_display = []
    for item, data in special_inventory.items():
        if data["quantity"] > 0:
            special_display.append(f"{item} x{data['quantity']}")

    print(f"✨ Vật phẩm đặc biệt: {', '.join(special_display) if special_display else 'Trống'}")
    print("─" * 50)

# =============================================================================
# GAME MECHANICS
# =============================================================================

class QuizGame:
    def __init__(self):
        self.score = 0
        self.wrong_answers = 0
        self.inventory = []
        self.special_inventory = {item: {"price": data["price"], "description": data["description"], "quantity": 0} 
                                for item, data in special_items.items()}
        self.coins = 5  # Xu khởi đầu
        self.used_questions = {"easy": [], "medium": [], "hard": []}
        self.time_bonus = 0  # Thời gian thêm từ vật phẩm

    def get_question(self, difficulty="random"):
        """Lấy câu hỏi theo độ khó"""
        if difficulty == "random":
            difficulty = random.choices(["easy", "medium", "hard"], weights=[50, 30, 20])[0]

        question_pool = {
            "easy": easy_questions,
            "medium": medium_questions,
            "hard": hard_questions
        }

        available = [q for i, q in enumerate(question_pool[difficulty]) 
                    if i not in self.used_questions[difficulty]]

        if not available:
            self.used_questions[difficulty] = []
            available = question_pool[difficulty]

        question = random.choice(available)
        question_index = question_pool[difficulty].index(question)
        self.used_questions[difficulty].append(question_index)

        return question, difficulty

    def use_hint(self, question):
        """Sử dụng gợi ý"""
        if self.special_inventory["🔍 Kính lúp thông minh"]["quantity"] > 0:
            self.special_inventory["🔍 Kính lúp thông minh"]["quantity"] -= 1
            print(f"💡 Gợi ý: {question['hint']}")
            return True
        else:
            print("❌ Bạn không có kính lúp thông minh!")
            return False

    def use_arrow(self, question):
        """Sử dụng mũi tên may mắn để loại bỏ 2 đáp án sai"""
        if self.special_inventory["🎯 Mũi tên may mắn"]["quantity"] > 0:
            self.special_inventory["🎯 Mũi tên may mắn"]["quantity"] -= 1

            # Tìm 2 đáp án sai để loại bỏ
            wrong_options = [opt for opt in question["options"] if not opt.startswith(question["answer"])]
            removed_options = random.sample(wrong_options, min(2, len(wrong_options)))

            print("🎯 Mũi tên may mắn đã loại bỏ các đáp án:")
            for opt in removed_options:
                print(f"   ❌ {opt}")

            # Hiển thị lại câu hỏi với đáp án còn lại
            remaining_options = [opt for opt in question["options"] if opt not in removed_options]
            print(f"\n📝 {question['question']}")
            for option in remaining_options:
                print(f"   {option}")
            return True
        else:
            print("❌ Bạn không có mũi tên may mắn!")
            return False

    def ask_question_with_timer(self, question, difficulty):
        """Hỏi câu hỏi với thời gian giới hạn"""
        time_limit = {"easy": 15, "medium": 20, "hard": 25}[difficulty] + self.time_bonus

        print(f"\n🎯 ĐỘ KHÓ: {difficulty.upper()}")
        print(f"📂 CHUYÊN MỤC: {question['category']}")
        print(f"⏰ THỜI GIAN: {time_limit} giây")
        points = {"easy": 1, "medium": 2, "hard": 3}[difficulty]
        print(f"💎 ĐIỂM THƯỞNG: {points} điểm")

        print(f"\n📝 {question['question']}")
        for option in question["options"]:
            print(f"   {option}")

        # Tùy chọn sử dụng vật phẩm
        print(f"\n🛠️ VẬT PHẨM CÓ THỂ DÙNG:")
        print(f"   H - Gợi ý (còn {self.special_inventory['🔍 Kính lúp thông minh']['quantity']})")
        print(f"   R - Loại bỏ 2 đáp án (còn {self.special_inventory['🎯 Mũi tên may mắn']['quantity']})")

        start_time = time.time()

        while True:
            elapsed = time.time() - start_time
            remaining = max(0, time_limit - elapsed)

            if remaining == 0:
                print("\n⏰ HẾT THỜI GIAN!")
                return "TIMEOUT"

            try:
                answer = input(f"\n⏳{remaining:.0f}s - Chọn (A/B/C/D/H/R): ").upper().strip()

                if answer == "H":
                    if self.use_hint(question):
                        continue
                elif answer == "R":
                    if self.use_arrow(question):
                        continue
                elif answer in ['A', 'B', 'C', 'D']:
                    return answer
                else:
                    print("❗ Chọn A/B/C/D hoặc H(gợi ý)/R(mũi tên)!")

            except KeyboardInterrupt:
                return "QUIT"

    def shop(self):
        """Cửa hàng vật phẩm"""
        while True:
            clear_screen()
            display_header()
            print(f"🛒 CỬA HÀNG VẬT PHẨM (Xu hiện tại: {self.coins})")
            print("═" * 60)

            for i, (item, data) in enumerate(special_items.items(), 1):
                status = f"(Đang có: {self.special_inventory[item]['quantity']})"
                print(f"{i}. {item} - {data['price']} xu")
                print(f"   📖 {data['description']} {status}")
                print()

            print("0. Quay lại game")
            print("═" * 60)

            try:
                choice = input("👉 Chọn vật phẩm muốn mua (0-4): ").strip()

                if choice == "0":
                    break
                elif choice in ["1", "2", "3", "4"]:
                    item_list = list(special_items.keys())
                    selected_item = item_list[int(choice) - 1]
                    price = special_items[selected_item]["price"]

                    if self.coins >= price:
                        self.coins -= price
                        self.special_inventory[selected_item]["quantity"] += 1
                        print(f"✅ Đã mua {selected_item}!")
                        input("Nhấn Enter để tiếp tục...")
                    else:
                        print(f"❌ Không đủ xu! Cần {price} xu.")
                        input("Nhấn Enter để tiếp tục...")
                else:
                    print("❗ Chọn số từ 0-4!")

            except (ValueError, IndexError):
                print("❗ Lựa chọn không hợp lệ!")
                input("Nhấn Enter để tiếp tục...")

    def handle_correct_answer(self, difficulty, question):
        """Xử lý khi trả lời đúng"""
        points = {"easy": 1, "medium": 2, "hard": 3}[difficulty]
        self.score += points
        self.inventory.append(question["reward"])
        self.coins += points

        print(f"✅ CHÍNH XÁC! +{points} điểm, +{points} xu")
        print(f"🎁 Nhận được: {question['reward']}")

        # Bonus xu cho streak
        if len(self.inventory) >= 5:
            bonus = len(self.inventory) // 5
            self.coins += bonus
            print(f"🔥 Streak bonus: +{bonus} xu!")

    def handle_wrong_answer(self, question):
        """Xử lý khi trả lời sai"""
        # Kiểm tra bùa hộ mệnh
        if self.special_inventory["🛡️ Bùa hộ mệnh"]["quantity"] > 0:
            self.special_inventory["🛡️ Bùa hộ mệnh"]["quantity"] -= 1
            print("🛡️ BÙA HỘ MỆNH đã kích hoạt! Bạn được miễn phạt lần này!")
            print(f"💡 Đáp án đúng là: {question['answer']}")
            return

        self.wrong_answers += 1
        print(f"❌ SAI RỒI! Đáp án đúng là: {question['answer']}")

        # Thụt lùi
        if self.score > 0:
            lost_points = min(1, self.score)
            self.score -= lost_points

            if self.inventory:
                lost_item = self.inventory.pop()
                print(f"📉 Bị thụt lùi {lost_points} điểm và mất: {lost_item}")
            else:
                print(f"📉 Bị thụt lùi {lost_points} điểm")

    def show_leaderboard(self):
        """Hiển thị bảng xếp hạng"""
        clear_screen()
        display_header()

        leaderboard = load_leaderboard()
        leaderboard.sort(key=lambda x: x["score"], reverse=True)

        print("🏆 BẢNG XẾP HẠNG TOP 10:")
        print("═" * 60)

        if not leaderboard:
            print("   Chưa có ai trên bảng xếp hạng!")
        else:
            for i, record in enumerate(leaderboard[:10], 1):
                medal = ["🥇", "🥈", "🥉"][i-1] if i <= 3 else f"{i:2d}."
                print(f"{medal} {record['name']} - {record['score']} điểm - {record['items']} vật phẩm")

        print("═" * 60)
        input("Nhấn Enter để tiếp tục...")

    def save_score(self, player_name):
        """Lưu điểm vào bảng xếp hạng"""
        leaderboard = load_leaderboard()

        record = {
            "name": player_name,
            "score": self.score,
            "items": len(self.inventory),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        leaderboard.append(record)
        save_leaderboard(leaderboard)

        print(f"💾 Đã lưu điểm của {player_name}: {self.score} điểm!")

# =============================================================================
# MAIN GAME LOOP
# =============================================================================

def main_menu():
    """Menu chính"""
    game = QuizGame()

    while True:
        clear_screen()
        display_header()

        print("🎯 MENU CHÍNH:")
        print("1. 🎮 Bắt đầu chơi")
        print("2. 🛒 Cửa hàng")
        print("3. 🏆 Bảng xếp hạng") 
        print("4. 📋 Hướng dẫn")
        print("5. 🚪 Thoát game")
        print("═" * 60)

        choice = input("👉 Chọn tùy chọn (1-5): ").strip()

        if choice == "1":
            start_game(game)
        elif choice == "2":
            game.shop()
        elif choice == "3":
            game.show_leaderboard()
        elif choice == "4":
            show_instructions()
        elif choice == "5":
            print("👋 Cảm ơn bạn đã chơi! Hẹn gặp lại!")
            break
        else:
            print("❗ Lựa chọn không hợp lệ!")
            input("Nhấn Enter để tiếp tục...")

def show_instructions():
    """Hiển thị hướng dẫn"""
    clear_screen()
    display_header()

    print("📋 HƯỚNG DẪN CHƠI:")
    print("═" * 60)
    print("🎯 MỤC TIÊU:")
    print("   • Đạt 10 điểm để chiến thắng")
    print("   • Tránh sai quá 3 lần (Game Over)")
    print()
    print("📊 HỆ THỐNG ĐIỂM:")
    print("   • Câu dễ: 1 điểm + 1 xu")
    print("   • Câu trung bình: 2 điểm + 2 xu") 
    print("   • Câu khó: 3 điểm + 3 xu")
    print()
    print("⏰ THỜI GIAN:")
    print("   • Câu dễ: 15 giây")
    print("   • Câu trung bình: 20 giây")
    print("   • Câu khó: 25 giây")
    print()
    print("🛒 VẬT PHẨM ĐẶC BIỆT:")
    print("   • 🛡️ Bùa hộ mệnh (3 xu): Miễn 1 lần sai")
    print("   • 🔍 Kính lúp (2 xu): Hiện gợi ý")
    print("   • ⏰ Đồng hồ (4 xu): +10 giây cho câu hỏi")
    print("   • 🎯 Mũi tên (5 xu): Loại bỏ 2 đáp án sai")
    print()
    print("💡 MẸO:")
    print("   • Tích lũy xu để mua vật phẩm hữu ích")
    print("   • Sử dụng vật phẩm đúng lúc")
    print("   • Càng nhiều câu đúng liên tiếp, càng nhiều xu bonus")
    print("═" * 60)

    input("Nhấn Enter để quay lại menu...")

def start_game(game):
    """Bắt đầu trò chơi"""
    clear_screen()
    display_header()

    player_name = input("👤 Nhập tên của bạn: ").strip()
    if not player_name:
        player_name = "Người chơi ẩn danh"

    print(f"\n🎉 Chào mừng {player_name}!")
    print("🚀 Trò chơi bắt đầu trong...")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)

    # Reset game state
    game.__init__()

    # Main game loop
    while True:
        # Kiểm tra điều kiện thắng
        if game.score >= 10:
            clear_screen()
            display_header()
            print("🎉🎉🎉 CHIẾN THẮNG HOÀN HẢO! 🎉🎉🎉")
            print(f"🏆 Điểm cuối cùng: {game.score}/10")
            print(f"🎒 Tổng vật phẩm: {len(game.inventory)}")
            print(f"💰 Xu còn lại: {game.coins}")
            print("\n🎁 KHO BÁUBẬU CỦA BẠN:")
            for i, item in enumerate(game.inventory, 1):
                print(f"   {i:2d}. {item}")

            game.save_score(player_name)
            input("\nNhấn Enter để quay lại menu...")
            break

        # Kiểm tra điều kiện thua  
        if game.wrong_answers >= 3:
            clear_screen()
            display_header()
            print("💀💀💀 GAME OVER! 💀💀💀")
            print(f"🏆 Điểm cuối cùng: {game.score}/10")
            print(f"🎒 Vật phẩm thu được: {len(game.inventory)}")
            print(f"💰 Xu còn lại: {game.coins}")

            if game.inventory:
                print("\n🎁 VẬT PHẨM ĐÃ THU THẬP:")
                for i, item in enumerate(game.inventory, 1):
                    print(f"   {i:2d}. {item}")

            game.save_score(player_name)
            input("\nNhấn Enter để quay lại menu...")
            break

        clear_screen()
        display_header()
        display_status(game.score, game.wrong_answers, game.inventory, game.special_inventory, game.coins)

        # Lấy câu hỏi
        question, difficulty = game.get_question()

        # Hỏi câu hỏi với timer
        user_answer = game.ask_question_with_timer(question, difficulty)

        if user_answer == "QUIT":
            print("\n👋 Đã thoát game!")
            break
        elif user_answer == "TIMEOUT":
            print("⏰ Hết thời gian! Tính là câu sai.")
            game.handle_wrong_answer(question)
        elif user_answer == question["answer"]:
            game.handle_correct_answer(difficulty, question)
        else:
            game.handle_wrong_answer(question)

        input("\n⏸️ Nhấn Enter để tiếp tục...")

# =============================================================================
# CHẠY GAME
# =============================================================================

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Cảm ơn bạn đã chơi! Hẹn gặp lại!")
    except Exception as e:
        print(f"\n❗ Có lỗi xảy ra: {e}")
        print("🔧 Vui lòng khởi động lại game!")