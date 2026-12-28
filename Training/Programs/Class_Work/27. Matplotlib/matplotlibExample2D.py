import matplotlib.pyplot as plt
import numpy as np
matches = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

#FCB
team1 = np.random.randint(1,100, size=9)
team2 = np.random.randint(1,100, size=9)
#RM
team3 = np.random.randint(1,100, size=9)
team4 = np.random.randint(1,100, size=9)

def line_chart():
    plt.figure("Line Chart",figsize=(18,10))
    plt.subplot(1,2,1)
    plt.plot(matches, team1, marker='o', color='red', linestyle='--', label='Team 1', linewidth=2)
    plt.plot(matches, team2, marker='o', color='blue', linestyle='--', label='Team 2', linewidth=2)
    plt.subplot(1,2,2)
    plt.plot(matches, team3, marker='o', color='red', linestyle='--', label='Team 1', linewidth=2)
    plt.plot(matches, team4, marker='o', color='blue', linestyle='--', label='Team 2', linewidth=2)
    plt.xlabel("Matched")
    plt.ylabel("Performance")
    # plt.suptitle("FCB Vs RM Perfomance Comparison")
    plt.title("FCB Vs RM Perfomance Comparison")
    plt.legend(loc="lower right")
    plt.show()
def line_with_bar_chart():
    plt.figure("Line Chart",figsize=(18,10))
    plt.subplot(1,2,1)
    plt.title("FC Barcelona Score", fontsize=18)
    plt.bar(matches, team1, color='red', label='Team 1')
    plt.plot(matches, team1, marker='o', color='yellow', linestyle='-', label='Team 1', linewidth=2)
    plt.bar(matches, team2, color='blue', label='Team 2')
    plt.plot(matches, team2, marker='o', color='black', linestyle='-', label='Team 2', linewidth=2)
    plt.subplot(1,2,2)
    plt.title("Real Madrid Score", fontsize=18)
    plt.bar(matches, team3, color='red', label='Team 1')
    plt.plot(matches, team3, marker='o', color='yellow', linestyle='-', label='Team 1', linewidth=2)
    plt.bar(matches, team4, color='blue', label='Team 2')
    plt.plot(matches, team4, marker='o', color='black', linestyle='-', label='Team 2', linewidth=2)
    plt.xlabel("Matched")
    plt.ylabel("Performance")
    plt.suptitle("FCB Vs RM Perfomance Comparison", fontsize=20)
    plt.legend(loc="lower right")
    plt.show()
def bar_chart():
    plt.figure("Bar Chart",figsize=(18,10))
    plt.subplot(1,2,1)
    plt.bar(matches, team1, color='red', label='Team 1')
    plt.bar(matches, team2, color='blue', label='Team 2')
    plt.subplot(1,2,2)
    plt.bar(matches, team3, color='red', label='Team 1')
    plt.bar(matches, team4, color='blue', label='Team 2')
    plt.xlabel("Matched")
    plt.ylabel("Performance")
    # plt.suptitle("FCB Vs RM Perfomance Comparison")
    plt.title("FCB Vs RM Perfomance Comparison")
    plt.legend(loc="lower right")
    plt.show()
def all_in_one():
    matches = np.array([1, 2, 3, 4, 5, 6])
    #FCB
    fcb1 = np.random.randint(1,100, size=6)
    fcb2 = np.random.randint(1,100, size=6)
    #RM
    rm1 = np.random.randint(1,100, size=6)
    rm2 = np.random.randint(1,100, size=6)

    print("Matches : ",matches)
    print("FC Barcelona",fcb1,fcb2)
    print("Real Madrid",rm1,rm2)

    #==================================First Window or Figure==========================================
    plt.figure("First Figure",figsize=(15,8))
    #first subplot with bar simple
    plt.subplot(1,2,1)
    plt.bar(matches,fcb1,label="FCB")
    plt.bar(matches,rm1,label="RM")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)


    #second subplot with bar simple
    plt.subplot(1,2,2)
    plt.bar(matches,fcb2)
    plt.bar(matches,rm2)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)
    plt.suptitle("Performance RM VS FCB", fontsize=22)


    #==================================Second Window or Figure==========================================

    plt.figure("Second Figure",figsize=(15,8))
    #first subplot with bar and lines
    plt.subplot(1,2,1)
    plt.bar(matches,fcb1, label="FCB Match 1")
    plt.plot(matches,fcb1, color="red", marker="o")
    plt.bar(matches,rm1, label="RM Match 1")
    plt.plot(matches,rm1, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    plt.title("Performance RM VS FCB", fontsize=22)


    #second subplot with bar and lines
    plt.subplot(1,2,2)
    plt.bar(matches,fcb2, label="FCB Match 1")
    plt.plot(matches,fcb2, color="red", marker="o")
    plt.bar(matches,rm2, label="RM Match 1")
    plt.plot(matches,rm2, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    plt.title("Performance RM VS FCB", fontsize=22)


    plt.legend(fontsize=15)
    plt.tight_layout()
    plt.show()
def all_4_plots_in_one_fig():
    matches = np.array([1, 2, 3, 4, 5, 6])
    #FCB
    fcb1 = np.random.randint(1,100, size=6)
    fcb2 = np.random.randint(1,100, size=6)
    #RM
    rm1 = np.random.randint(1,100, size=6)
    rm2 = np.random.randint(1,100, size=6)

    print("Matches : ",matches)
    print("FC Barcelona",fcb1,fcb2)
    print("Real Madrid",rm1,rm2)

    #==================================First rows plots==========================================
    plt.figure("First Figure",figsize=(15,10))
    #first subplot with bar simple
    plt.subplot(2,2,1)
    plt.bar(matches,fcb1,label="FCB")
    plt.bar(matches,rm1,label="RM")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)


    #second subplot with bar simple
    plt.subplot(2,2,2)
    plt.bar(matches,fcb2)
    plt.bar(matches,rm2)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)
    plt.suptitle("Performance RM VS FCB", fontsize=22)


    #==================================Second row's plots==========================================

    #first subplot with bar and lines
    plt.subplot(2,2,3)
    plt.bar(matches,fcb1, label="FCB Match 1")
    plt.plot(matches,fcb1, color="red", marker="o")
    plt.bar(matches,rm1, label="RM Match 1")
    plt.plot(matches,rm1, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)


    #second subplot with bar and lines
    plt.subplot(2,2,4)
    plt.bar(matches,fcb2, label="FCB Match 1")
    plt.plot(matches,fcb2, color="red", marker="o")
    plt.bar(matches,rm2, label="RM Match 1")
    plt.plot(matches,rm2, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)

    plt.legend(fontsize=15)
    plt.tight_layout()
    plt.show()

def all_10_plots_in_one_fig():
    matches = np.array([1, 2, 3, 4, 5, 6])
    #FCB
    fcb1 = np.random.randint(1,100, size=6)
    fcb2 = np.random.randint(1,100, size=6)
    #RM
    rm1 = np.random.randint(1,100, size=6)
    rm2 = np.random.randint(1,100, size=6)
    print("Matches : ",matches)
    print("FC Barcelona",fcb1,fcb2)
    print("Real Madrid",rm1,rm2)
    #==================================First rows plots==========================================
    plt.figure("First Figure",figsize=(25,50))
    #first subplot with bar simple
    plt.subplot(6,2,1)
    plt.bar(matches,fcb1,label="FCB")
    plt.bar(matches,rm1,label="RM")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with bar simple
    plt.subplot(6,2,2)
    plt.bar(matches,fcb2)
    plt.bar(matches,rm2)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)
    plt.suptitle("Performance RM VS FCB", fontsize=22)
    #==================================Second row's plots==========================================
    #first subplot with bar and lines
    plt.subplot(6,2,3)
    plt.bar(matches,fcb1, label="FCB Match 1")
    plt.plot(matches,fcb1, color="red", marker="o")
    plt.bar(matches,rm1, label="RM Match 1")
    plt.plot(matches,rm1, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with bar and lines
    plt.subplot(6,2,4)
    plt.bar(matches,fcb2, label="FCB Match 1")
    plt.plot(matches,fcb2, color="red", marker="o")
    plt.bar(matches,rm2, label="RM Match 1")
    plt.plot(matches,rm2, color="black", marker="p")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)
    plt.legend(fontsize=15)
    #==================================Third row's plots==========================================
    #first subplot with scatter
    plt.subplot(6,2,5)
    plt.scatter(matches,fcb1, label="FCB Match 1")
    plt.scatter(matches,rm1, label="RM Match 1")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with scatter
    plt.subplot(6,2,6)
    plt.scatter(matches,fcb2, label="FCB Match 1")
    plt.scatter(matches,rm2, label="RM Match 1")
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("Second Match", fontsize=18)
    plt.legend(fontsize=15)
    #==================================Fourth row's plots==========================================
    #first subplot with scatter
    plt.subplot(6,2,7)
    plt.stackplot(matches,fcb1,rm1, labels=["FCB 1","RM 1"])
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with scatter
    plt.subplot(6,2,8)
    plt.stackplot(matches,fcb2,rm2, labels=["FCB 2","RM 2"])
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    plt.title("Second Match", fontsize=18)
    plt.legend(fontsize=15)
    #==================================Fifth row's plots==========================================
    #first subplot with scatter
    plt.subplot(6,2,9)
    plt.pie(fcb1, labels=fcb1)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with scatter
    plt.subplot(6,2,10)
    plt.pie(rm1, labels=rm1)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    plt.title("Second Match", fontsize=18)
    plt.legend(fontsize=15)
    #==================================Sixth's row's plots==========================================
    #first subplot with scatter
    plt.subplot(6,2,11)
    plt.pie(fcb2, labels=fcb2)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    #second subplot with scatter
    plt.subplot(6,2,12)
    plt.pie(rm2, labels=rm2)
    plt.xlabel("Performance", fontsize=12)
    plt.ylabel("Matches", fontsize=12)
    plt.title("First Match", fontsize=18)
    plt.title("Second Match", fontsize=18)
    plt.legend(fontsize=15)


    plt.tight_layout()
    plt.show()
# line_chart()
# bar_chart()
# line_with_bar_chart()
# all_in_one()
# all_4_plots_in_one_fig()
all_10_plots_in_one_fig()
