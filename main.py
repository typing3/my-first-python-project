# ========================================================
# PROJECT: ARCADE WELCOME SYSTEM (MY FIRST PYTHON SCRIPT)
# ========================================================

# --- STEP 1: VARIABLE DECLARATION & INITIALIZATION ---
# Here we are storing a String (text) data type inside a variable
player_name = "Alex"

# Here we are storing an Integer (whole number) data type inside a variable
current_points = 30

# Here we are storing a Boolean (True/False) data type inside a variable
account_active = True


# --- STEP 2: EXECUTING AN OUTPUT OPERATOR ---
# The print() function displays information onto the monitor screen
print("Initializing Google Cloud Arcade Tracking Profile...")
print("Welcome Back, " + player_name + "!")


# --- STEP 3: CONDITIONAL EVALUATION (SYNTAX LOGIC) ---
# We use an 'if' statement to make a decision based on our variables.
# Note the strict colon (:) at the end of the lines!
if current_points >= 50:
    # This line is indented by 4 spaces. It only runs if the score is 50+
    print("Status: Target Achieved. You qualify for the Arcade Swag Counter!")
else:
    # This line runs if the condition above is false (under 50 points)
    print("Status: In Progress. You need " + str(50 - current_points) + " more points for Tier 1.")


# --- STEP 4: VERIFYING SYSTEM STATE ---
if account_active == True:
    print("System Check: Profile is active and tracking for July Facilitator.")
