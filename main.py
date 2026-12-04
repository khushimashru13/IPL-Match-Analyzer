from ipl_analyzer import IPLAnalyzer

def show_menu():
    print("\n===== IPL MATCH ANALYZER =====")
    print("1. Dataset overview")
    print("2. Team performance")
    print("3. Toss analysis")
    print("4. Venue analysis")
    print("5. Top Player of the Match winners")
    print("6. Head-to-head record")
    print("7. Show charts")
    print("8. Save report")
    print("0. Exit")

def main():
    try:
        analyzer = IPLAnalyzer("matches.csv")
        analyzer.load_data()
    except FileNotFoundError:
        print("Error: matches.csv was not found.")
        print("Place matches.csv in the same folder as main.py.")
        return
    except Exception as error:
        print(f"Could not load the dataset: {error}")
        return

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                analyzer.dataset_overview()
            elif choice == "2":
                analyzer.team_performance()
            elif choice == "3":
                analyzer.toss_analysis()
            elif choice == "4":
                venue = input("Enter venue name: ").strip()
                analyzer.venue_analysis(venue)
            elif choice == "5":
                analyzer.top_player_awards()
            elif choice == "6":
                team1 = input("Enter first team: ").strip()
                team2 = input("Enter second team: ").strip()
                analyzer.head_to_head(team1, team2)
            elif choice == "7":
                analyzer.show_charts()
            elif choice == "8":
                filename = input("Enter file name (e.g. summary.txt): ").strip()
                analyzer.save_report(filename or "summary.txt")
            elif choice == "0":
                print("Thank you for using IPL Match Analyzer.")
                break
            else:
                print("Invalid input. Please enter a number from 0 to 8.")
        except ValueError as error:
            print(error)
        except Exception as error:
            print(f"Something went wrong: {error}")

if __name__ == "__main__":
    main()
