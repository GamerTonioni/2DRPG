# import sqlite3
# import tkinter as tk
# from tkinter import Label

#plan - check if player is signed in, if not load login system
#option - 1)login 2)register
#login - enter username and password, if correct, load account and load game
#register - enter username and password, if username is not taken, add to database and load game
#if player quits the game, ask if player want to save stats
#if yes, save stats to database, if not, quit game anc quit connections from database
import sqlite3
import tkinter as tk
from tkinter import Label

class LoginWindow:
    def __init__(self, master):
        self.logged_in = False
        self.running = False
        self.new = None
        self.master = master
        self.master.title("Login System")
        self.intro_label = Label(self.master, text = "Please sign in to continue")
        self.intro_label.grid(row=0, column=0,padx=5, pady=5)  # Specify the row and column positions
        self.master.geometry("300x150")  # Set the size of the window

        #set position of window to centre of screen
        self.master.update_idletasks()
        self.width = self.master.winfo_width()
        self.height = self.master.winfo_height()
        self.x = (self.master.winfo_screenwidth() // 2) - (self.width // 2)
        self.y = (self.master.winfo_screenheight() // 2) - (self.height // 2)
        self.master.geometry('{}x{}+{}+{}'.format(self.width, self.height, self.x, self.y))

        # Create labels and entries for username and password
        self.username_label = Label(self.master, text="Username:")
        self.username_label.grid(row=1, column=0, padx=5, pady=5)
        self.username_entry = tk.Entry(self.master)
        self.username_entry.grid(row=1, column=1, padx=5, pady=5)
        self.username = self.username_entry.get()
        self.current_username = ''

        self.password_label = Label(self.master, text="Password:")
        self.password_label.grid(row=2, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(self.master, show="*")
        self.password_entry.grid(row=2, column=1, padx=5, pady=5)

        # Create a login button
        self.login_button = tk.Button(self.master, text="Login", command=self.login)
        self.login_button.grid(row=3, column=1, padx=5, pady=5)

        # Create a register button
        self.register_button = tk.Button(self.master, text="Register", command=self.register)
        self.register_button.grid(row=3, column=0, padx=5, pady=5)

        # Create a label to display login status
        self.login_status_label = Label(self.master, text="")
        self.login_status_label.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    def login(self):
        # Get username and password from entries
        username = self.username_entry.get()
        password = self.password_entry.get()
        self.current_username = username

        # Check if username and password are correct
        credentials = self.check_credentials(username, password)
        if credentials["success"]:
            self.new = False
            self.logged_in = True
            self.login_status_label.config(text="Login successful.", fg="green")
            self.master.destroy()
            self.game_start()
        else:
            self.login_status_label.config(text="Incorrect username or password.", fg="red")
    
    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        self.current_username = username
        if username != "" and password != "":
            # Open database connection
            conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
            c = conn.cursor()
            # Check if user already exists
            c.execute("SELECT * FROM users WHERE username=?", (username,))
            result = c.fetchone()
            if result is None:
                self.new = True
                # Insert new user into database
                c.execute("INSERT INTO users (username, password) VALUES (?,?)", (username, password))
                conn.commit()
                # Show success message
                self.login_status_label.config(text="Account created successfully!", fg="green")
                self.register_stats(username)
                self.logged_in = True
                self.master.destroy()
                self.game_start()
            else:
                # Show error message
                self.login_status_label.config(text="Username already exists.", fg="red")
            # Close database connection
            conn.close()
        else:
            # Show error message
            self.login_status_label.config(text="Username and password cannot be empty.", fg="red")
    
    def check_credentials(self, username, password):
        # Open database connection
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
        c = conn.cursor()

        # Check if user exists and password is correct
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        result = c.fetchone()

        # Fetch user's stats
        stats = {"enemy_defeated": 0, "health": 1, "attack": 1, "speed": 1, "exp":1}
        if result is not None:
            c.execute("SELECT * FROM stats WHERE username=?", (username,))
            stats_row = c.fetchone()
            if stats_row is not None:
                stats = {"enemy_defeated": stats_row[1], "health": stats_row[2],
                         "attack": stats_row[3],"speed":stats_row[4],"exp":stats_row[5]}

        # Close database connection
        conn.close()

        # Return login status and user stats as a dictionary
        return {"success": result is not None, "stats": stats}

    def register_stats(self, username):
        # Open database connection
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
        c = conn.cursor()

        # Insert new stats for user into database
        c.execute("INSERT INTO stats VALUES (?,?,?,?,?,?)", (username, 0, 100, 50 , 2, 0))
        
        conn.commit()

        # Close database connection
        conn.close()
    
    def get_user_stats(self,username,player):
        # establish a connection to the database
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
        
        # create a cursor object
        c = conn.cursor()
        
        # execute the SQL query
        c.execute("SELECT * FROM stats WHERE username =:username", {'username': username})

        data = c.fetchone() # fetches one row of data
        username, enemy_defeated, health, attack, speed, exp = data

        player.username = username
        player.enemy_defeated = enemy_defeated
        player.stats['health'] = health
        player.stats['attack'] = attack
        player.stats['speed'] = speed
        player.exp = exp
        
        # close the cursor and connection
        c.close()
        conn.close()
    
    def get_all_users(self):#gets all info from users table
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users")
        rows = c.fetchall()
        conn.close()
        return rows

    def get_all_stats(self):#gets all info from stats table
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
        c = conn.cursor()
        c.execute("SELECT * FROM stats")
        rows = c.fetchall()
        conn.close()
        return rows

    def update_stats_in_database(self,player):
        if self.logged_in == True:
            conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
            c = conn.cursor()
            c.execute(f"UPDATE stats SET enemy_defeated = {player.enemy_defeated}, "
              f"health = {player.stats['health']}, "
              f"attack = {player.stats['attack']}, "
              f"speed = {player.stats['speed']}, "
              f"exp = {player.exp} "
              f"WHERE username = '{self.current_username}'")
            conn.commit()
            conn.close()

    def handle_player_death(self,player):
        if player.check_death():
            # Connect to the database
            conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')
            c = conn.cursor()

            # Delete the rows that satisfy the condition from the "users" table
            c.execute("DELETE FROM users WHERE username = ?", self.current_username)
            c.execute("DELETE FROM stats WHERE username = ?", self.current_username)

            # Commit the changes to the database
            conn.commit()

            # Close the database connection
            conn.close()

    def game_quit(self):
        if self.running == False:
            self.logged_in = False
            self.new = False

    def game_start(self):
        if self.logged_in == True:
            self.running = True

    def run(self):
        
        # Connect to the database (creates the database if it doesn't exist)
        conn = sqlite3.connect('Programming Project/Code/Prototype 4/Stage 1 Proof - Finishing Touches/users.db')

        # Create a cursor object to execute SQL commands
        c = conn.cursor()
        
        # Create the "users" table with columns "username" and "password"
        c.execute('''CREATE TABLE IF NOT EXISTS users
                    (username TEXT PRIMARY KEY NOT NULL,
                    password TEXT NOT NULL)''')
        
        # Create the "stats" table with columns "username", "enemy_defeated", "health", "attack", "speed", and "exp"
        c.execute('''CREATE TABLE IF NOT EXISTS stats
                    (username TEXT PRIMARY KEY NOT NULL,
                    enemy_defeated INTEGER DEFAULT 0,
                    health INTEGER DEFAULT 0,
                    attack INTEGER DEFAULT 0,
                    speed INTEGER DEFAULT 0,
                    exp INTEGER DEFAULT 0)''')

        # Save (commit) the changes
        conn.commit()

        # Create the login window
        root = tk.Tk()
        login_window = LoginWindow(root)
        users = login_window.get_all_users()
        stats = login_window.get_all_stats()
        print('before us:',users)
        print('before st:',stats)
        root.mainloop()
        users = login_window.get_all_users()
        stats = login_window.get_all_stats()
        print('after us:',users)
        print('after st:',stats)
        login_window.game_quit()

        # Close the connection
        conn.close()