print("welcome to Library")
def run():
    print("press 2 for exit")
    print("press 1 to continue")
    

    a = int(input("press 1 for continue and 2 for exit "))
    if a==1 :
         pass
    elif a==2 :
         print ("thanks for visiting")

def book():
    print("press 1 for:-- psychology of money ")
    print("press 2 for :--the curse of letting go ")
    print("press 3 for:-- rich dad poor dad ")
    print("press 4 for :--the art of living alone")

    
    b= int(input("enter your book number to continue "))
    if b==1 :
        print("book 1 = The most valuable part of this book is that it explicitly links personal finance with psychology.Saving investment strategies, decision-making—these have all been known as key parts of personal finance, but the psychological side is rarely explored, and that's what this book is about.Reading this plus another book on the operational side of personal finance—I Will Teach You To Be Rich, for example—will put you ahead of 99% of the population on managing your money")

        run()
    elif b==2 :
        print ("book 2 =The Curse of Letting Go is a collection of poems that speaks to the pain of unfinished goodbyes, the weight of memories, and the haunting silence after love fades. With raw emotion and poetic honesty, Prashant Paras writes not just about losing someone, but about losing parts of yourself in the process. If you haveve ever loved deeply, hurt silently, or waited endlessly— these words will feel like your own. ""Because letting go isn’t the end—it’s the beginning of carrying pain differently.")

        run()
    elif b==3 :
        print ("book 3 =Rich Dad Poor Dad by Robert Kiyosaki is a groundbreaking book that contrasts the financial philosophies of two father figures: his own Poor Dad, who represents traditional views on work and money, and his best friend's Rich Dad, who embodies entrepreneurial spirit and financial education. ")

        run()
    elif b==4 :
        print ("book 4 = Renuka Gavrani’s:The Art of Being Alone is a beautifully crafted guide for anyone seeking comfort in solitude. Many people believe being alone means loneliness. This book challenges that notion. It teaches readers how to embrace solitude as a tool for self-growth, mindfulness, and inner peace.The book is divided into insightful sections. Each one offers practical wisdom. It guides readers on how to enjoy one’s own company, nurture self-love, and find meaning in being alone. Gavrani blends personal experiences with philosophical reflections, making the book both relatable and thought-provoking. Her writing is simple yet profound. It is filled with reminders that being alone does not mean being lonely. It’s an opportunity to connect with oneself on a deeper level")

        run()
    else:
        print("book not found")
    
    
book()
