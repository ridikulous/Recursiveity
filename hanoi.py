
import time
towers = []
num_disks = 3
moves = 0

def initialize_game(disks=3):
    global towers, num_disks, moves
    num_disks = disks
    towers = [list(range(num_disks, 0, -1)), [], []]
    moves = 0

def print_board():
    global towers, moves
    print("\n" + "="*40)
    print(f"Moves: {moves}")
    print("  Tower 1    Tower 2    Tower 3")
    
    max_height = max(len(tower) for tower in towers)
    
    for level in range(max_height-1, -1, -1):
        line = ""
        for tower in towers:
            if level < len(tower):
                disk = tower[level]
                spaces = " " * (4 - disk)
                disk_str = "*" * disk
                line += f"{spaces}{disk_str}{spaces}   "
            else:
                line += "    -    "
        print(line)
    
    print("    |        |        |")
    print("    1        2        3")
    print("="*40)

def is_valid_move(from_tower, to_tower):
    global towers
    if not (1 <= from_tower <= 3 and 1 <= to_tower <= 3):
        return False
    if not towers[from_tower-1]:
        return False
    if towers[to_tower-1] and towers[to_tower-1][-1] < towers[from_tower-1][-1]:
        return False
    return True

def make_move(from_tower, to_tower):
    global towers, moves
    if is_valid_move(from_tower, to_tower):
        disk = towers[from_tower-1].pop()
        towers[to_tower-1].append(disk)
        moves += 1
        return True
    return False

def is_solved():
    global towers, num_disks
    return len(towers[2]) == num_disks

def solve_hanoi_ai(n, source, destination, othercolumn, delay=1.0):
    if n == 1:
        print(f"AI: Moving disk from tower {source} to tower {destination}")
        make_move(source, destination)
        print_board()
        time.sleep(delay)
        return
    
    solve_hanoi_ai(n-1, source, othercolumn, destination, delay)
    print(f"AI: Moving disk from tower {source} to tower {destination}")
    make_move(source, destination)
    print_board()
    time.sleep(delay)
    solve_hanoi_ai(n-1, othercolumn, destination, source, delay)

def play_manual():
    global num_disks, moves
    print("\n MANUAL PLAY MODE")
    print("Enter moves as 'from to' (e.g., '1 3' to move from tower 1 to tower 3)")
    print("Type 'quit' to return to main menu")
    
    while not is_solved():
        print_board()
        
        try:
            user_input = input("\nEnter your move (from to): ").strip().lower()
            
            if user_input == 'quit':
                break
                
            from_tower, to_tower = map(int, user_input.split())
            
            if make_move(from_tower, to_tower):
                print(" Valid move!")
            else:
                print(" Invalid move! Try again.")
                
        except (ValueError, IndexError):
            print(" Invalid input! Please enter two numbers (e.g., '1 3')")
    
    if is_solved():
        print_board()
        print(f"🎉 Congratulations! You solved it in {moves} moves!")
        min_moves = (2 ** num_disks) - 1
        print(f"💡 Minimum possible moves: {min_moves}")

def play_ai():
    global num_disks, moves
    print("\n🤖 AI SOLVER MODE")
    print("Watch as the AI solves the puzzle step by step...")
    
    delay = float(input("Enter delay between moves in seconds (0.5-3.0): ") or "1.0")
    delay = max(0.5, min(3.0, delay))
    
    print(f"\nStarting AI solution with {delay}s delay...")
    print_board()
    time.sleep(1)
    
    solve_hanoi_ai(num_disks, 1, 3, 2, delay)
    
    print(f" AI solved the puzzle in {moves} moves!")
    min_moves = (2 ** num_disks) - 1
    print(f"💡 This is the optimal solution ({min_moves} moves)")

def main():
    print("  TOWER OF HANOI GAME")
    print("="*40)
    
    while True:
        print("\n MAIN MENU:")
        print("1. Play manually")
        print("2. Watch AI solve")
        print("3. Change number of disks")
        print("4. Quit")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == '1':
            disks = int(input("Number of disks (3-8): ") or "3")
            disks = max(3, min(8, disks))
            initialize_game(disks)
            play_manual()
            
        elif choice == '2':
            disks = int(input("Number of disks (3-6 recommended): ") or "3")
            disks = max(3, min(6, disks))
            initialize_game(disks)
            play_ai()
            
        elif choice == '3':
            print("Number of disks can be set when starting a game mode.")
            
        elif choice == '4':
            print(" Thanks for playing!")
            break
            
        else:
            print(" Invalid choice! Please select 1-4.")


    main()
