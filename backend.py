import re
import requests
import random

RAPIDAPI_KEY = "656fc1d504mshdad4847d341977bp18f994jsndd1ef952884c"

RAPIDAPI_HOST = "boxing-data.p.rapidapi.com"
API_BASE_URL  = "https://boxing-data.p.rapidapi.com"

GYM_NAME     = "Southpaw Boxing Gym"
GYM_LOCATION = "47 Champion St, Downtown"
GYM_HOURS    = {
    "Monday–Friday": "6:00 AM – 9:00 PM",
    "Saturday":      "7:00 AM – 5:00 PM",
    "Sunday":        "Closed",
}
GYM_PHONE    = "(555) 742-1983"
GYM_EMAIL    = "info@southpawgym.com"

#  NEW DATA FOR FEATURES 
WORKOUTS = [
    "3 rounds: Jab-Cross-Hook (1-2-3), 10 burpees, 1 minute rest.",
    "5 rounds: Double Jab-Cross (1-1-2), 20 squats, 1 minute rest.",
    "4 rounds: Jab-Cross-Lead Hook-Cross (1-2-3-2), 15 pushups, 1 minute rest.",
    "3 rounds: Cross-Hook-Cross (2-3-2), 1 minute jump rope, 1 minute rest.",
    "6 rounds: Jab-Body Cross-Lead Hook to Head, 10 lunges per leg, 1 minute rest."
]

TRIVIA_QUESTIONS = [
    {"q": "Who won the historic 'Rumble in the Jungle'?", "options": ["A) Joe Frazier", "B) Muhammad Ali", "C) George Foreman"], "ans": "b"},
    {"q": "What weight class has a strict limit of 147 lbs?", "options": ["A) Lightweight", "B) Middleweight", "C) Welterweight"], "ans": "c"},
    {"q": "Who is known as 'Iron Mike'?", "options": ["A) Mike Tyson", "B) Mike McCallum", "C) Mike Weaver"], "ans": "a"},
    {"q": "Which boxer holds the record for the longest undefeated streak?", "options": ["A) Floyd Mayweather Jr.", "B) Rocky Marciano", "C) Julio César Chávez"], "ans": "c"}
]
# 

PATTERNS = {
    "greeting": [
        re.compile(r"\b(hi|hello|hey|howdy|sup|what'?s up|good (morning|afternoon|evening))\b", re.I),
        re.compile(r"^(yo|hiya|greetings|start|begin)\b", re.I),
    ],
    "gym_info": [
        re.compile(r"\b(hours?|open|close|closing|location|address|where|directions?|phone|contact|email|gym)\b", re.I),
    ],
    "boxer_stats": [
        re.compile(r"\b(stats?|record|fights?|boxer|fighter|look ?up|search|find|info(rmation)? (on|about)|who is)\b", re.I),
        re.compile(r"\b(wins?|losses?|knockouts?|ko|career)\b", re.I),
    ],
    "workout": [
        re.compile(r"\b(workout|routine|daily workout|generator|sweat)\b", re.I),
    ],
    "trivia": [
        re.compile(r"\b(trivia|quiz|game|play)\b", re.I),
    ],
    "bmr": [
        re.compile(r"\b(bmr|calorie|calories|calculator|cut weight|build muscle)\b", re.I),
    ],
    "equipment": [
        re.compile(r"\b(equipment|gear|gloves?|wraps?|buy|need|purchase|shop|kit|beginner|start(ing)?|new)\b", re.I),
    ],
    "punches": [
        re.compile(r"\b(punch(es)?|jab|cross|hook|uppercut|technique|how to (punch|hit|fight)|moves?|combos?|combinations?)\b", re.I),
        re.compile(r"\b(stance|footwork|form|basics?|fundamentals?|learn)\b", re.I),
    ],
    "booking": [
        re.compile(r"\b(book|schedule|sign ?up|register|class(es)?|session|join|enroll|reservation|reserve)\b", re.I),
    ],
    "pricing": [
        re.compile(r"\b(price|cost|membership|pay|fees?|rates?|money|much)\b", re.I),
    ],
    "coaches": [
        re.compile(r"\b(coach(es)?|trainer(s)?|instructors?|teach(es|er)?)\b", re.I),
    ],
    "diet": [
        re.compile(r"\b(diet|nutrition|eat|food|meals?|protein|water|hydrate)\b", re.I),
    ],
    "rules": [
        re.compile(r"\b(rules?|regulations?|allowed|banned|sparring rules?)\b", re.I),
    ],
    "kids": [
        re.compile(r"\b(kids?|children|age|minimum age|old|young|teens?|youth)\b", re.I),
    ],
    "goodbye": [
        re.compile(r"\b(bye|goodbye|see ya|later|quit|exit)\b", re.I),
    ],
    "smalltalk_how_are_you": [
        re.compile(r"\b(how are you|how'?s it going|how are things|how do you do|how are ya)\b", re.I),
    ],
    "smalltalk_identity": [
        re.compile(r"\b(who are you|what are you|are you (a )?(bot|human|ai)|your name)\b", re.I),
    ],
    "smalltalk_motivation": [
        re.compile(r"\b(motivate|motivation|give up|tired|hard|can'?t do this|inspire|pep talk)\b", re.I),
    ],
    "smalltalk_joke": [
        re.compile(r"\b(joke|funny|laugh|humor)\b", re.I),
    ],
    "smalltalk_thanks": [
        re.compile(r"\b(thanks?|thank you|appreciate|awesome|great|cool|nice)\b", re.I),
    ]
}

def reply_greeting():
    return (
        "Hello, welcome to Southpaw Boxing Gym. I am the virtual assistant.\n\n"
        "How can I help you today? Here are some topics I can assist with:\n\n"
        "  • Gym Info (hours, location, contact details)\n"
        "  • Boxer Stats (look up career records for professional boxers)\n"
        "  • Daily Workout (generate a random heavy bag combo)\n"
        "  • Boxing Trivia (test your boxing history knowledge)\n"
        "  • BMR Calculator (calculate daily calories for your goals)\n"
        "  • Classes (booking, pricing, and our coaches)\n"
        "  • General (nutrition, rules, and equipment)\n\n"
        "Please let me know what you'd like to explore."
    )

def reply_gym_info():
    hours_lines = "\n".join(
        f"    {day:<20} {time}" for day, time in GYM_HOURS.items()
    )
    return (
        f"Here is our basic information:\n\n"
        f"Location: {GYM_LOCATION}\n"
        f"Phone: {GYM_PHONE}\n"
        f"Email: {GYM_EMAIL}\n\n"
        f"Hours:\n{hours_lines}\n\n"
        "Walk-ins are always welcome, and your first session is free."
    )

def reply_workout():
    workout = random.choice(WORKOUTS)
    return f"Here is your randomly generated workout for today:\n\n🥊 {workout}\n\nWrap up those hands and let's get to work!"

def reply_equipment():
    return (
        "Here is a beginner equipment checklist:\n\n"
        "Essential Gear:\n"
        "  • Hand Wraps: To protect your knuckles and wrists (approx. $10–$15, 180-inch recommended).\n"
        "  • Boxing Gloves: 12 oz for bag work, 16 oz for sparring (approx. $40–$80).\n"
        "  • Mouthguard: Required for sparring (approx. $10–$30).\n"
        "  • Athletic Shoes: Light, flat-soled shoes.\n\n"
        "Optional Gear:\n"
        "  • Headgear: For regular sparring.\n"
        "  • Skipping Rope: For warm-ups.\n"
        "  • Groin Protector: Required for full sparring sessions.\n\n"
        "For your first month, just wraps and gloves are typically enough."
    )

def reply_punches():
    return (
        "Here is an overview of the four basic punches we teach:\n\n"
        "  1. Jab (Lead hand, straight): A fast punch used to measure distance and set up combinations.\n"
        "  2. Cross (Rear hand, straight): A powerful straight punch using hip and shoulder rotation.\n"
        "  3. Hook (Curved punch): Comes from the side targeting the jaw or body, using a compact pivoting motion.\n"
        "  4. Uppercut (Upward arc): Comes from below, targeting the chin. Very effective at close range.\n\n"
        "A standard starting combination is the Jab - Cross - Hook (1-2-3)."
    )

def reply_pricing():
    return (
        "Our membership and pricing details are as follows:\n\n"
        "  • Drop-in Class: $15 per session\n"
        "  • Basic Monthly: $60 per month (includes unlimited classes)\n"
        "  • Pro Monthly: $90 per month (classes, open gym access, and sparring)\n"
        "  • 1-on-1 Session: $40 per hour with a dedicated coach\n\n"
        "We also offer the first beginner class completely free of charge."
    )

def reply_coaches():
    return (
        "We have a dedicated coaching staff to help you reach your goals:\n\n"
        "  • Head Coach Marcus: Former Golden Gloves champion. Specializes in defensive slipping and counter-punching.\n"
        "  • Coach Sarah: Professional fighter with a 12-2 record. Focuses on conditioning and heavy bag drills.\n"
        "  • Coach 'Doc': Our veteran instructor, specializing in footwork and fundamentals.\n\n"
        "All of our coaches are available for private 1-on-1 sessions."
    )

def reply_diet():
    return (
        "Basic nutrition guidelines for boxing training:\n\n"
        "Pre-Workout (1-2 hours before):\n"
        "  • Consume complex carbohydrates (like oatmeal or brown rice) for sustained energy.\n"
        "  • A banana is also great for quick potassium.\n\n"
        "Post-Workout (within 45 minutes):\n"
        "  • Consume protein (chicken, eggs, or a protein shake) for muscle recovery.\n"
        "  • Hydrate well by drinking plenty of water.\n\n"
        "We recommend avoiding heavy meals directly before a training session."
    )

def reply_rules():
    return (
        "Gym & Sparring Rules:\n\n"
        "  1. Maintain a respectful environment. We are here to learn and improve.\n"
        "  2. Mouthguards and 16oz gloves are mandatory for all sparring sessions.\n"
        "  3. Only light, technical sparring is permitted unless explicitly approved by a coach.\n"
        "  4. Striking the back of the head, back, or below the belt is strictly prohibited.\n"
        "  5. Please wipe down your bags and equipment after use."
    )

def reply_kids():
    return (
        "Our Youth Boxing Program details:\n\n"
        "  • Minimum Age: 8 years old.\n"
        "  • Little Champs (Ages 8-12): Mondays & Wednesdays at 4:30 PM.\n"
        "  • Junior Varsity (Ages 13-16): Tuesdays & Thursdays at 4:30 PM.\n\n"
        "These classes focus heavily on cardio, coordination, and technique. Note that there is no head-contact sparring in the 'Little Champs' group."
    )

def reply_booking_start():
    return (
        "I can help you book a class.\n\n"
        "Our beginner class schedule:\n"
        "  • Mon / Wed / Fri: 6:30 AM, 12:00 PM, 6:00 PM\n"
        "  • Tue / Thu: 7:00 AM, 5:30 PM\n"
        "  • Saturday: 8:00 AM, 10:00 AM\n\n"
        "To get started, what is your full name?"
    )

def reply_booking_ask_day(name):
    return (
        f"Thank you, {name}.\n\n"
        "Which day works best for you to attend? (e.g., Monday, Tuesday)"
    )

def reply_booking_confirm(name, day):
    return (
        f"Your booking has been confirmed.\n\n"
        f"Name: {name}\n"
        f"Day: {day.capitalize()}\n"
        f"Location: {GYM_NAME}\n\n"
        "One of our coaches will reach out via email or phone to confirm the exact time slot with you. We look forward to seeing you."
    )

def reply_smalltalk_how_are_you():
    return "I am functioning normally, thank you for asking. How can I assist you with the gym today?"

def reply_smalltalk_identity():
    return "I am the virtual assistant for Southpaw Boxing Gym, designed to help answer your questions about our facilities, schedules, and general boxing information."

def reply_smalltalk_motivation():
    return "Consistency is key in any training program. Stay focused on your goals, get enough rest, and take it one step at a time. Let me know if you'd like to book a session."

def reply_smalltalk_joke():
    return "Why did the boxer bring string to the fight? Because he wanted to tie the score!"

def reply_smalltalk_thanks():
    return "You're welcome. Please let me know if you have any other questions."

def reply_goodbye():
    return "Goodbye. Thank you for reaching out to Southpaw Boxing Gym. Have a great day."

def reply_fallback(user_text):
    responses = [
        "I'm not quite sure I understood that. Could you try rephrasing? I can help with gym hours, booking classes, or looking up professional boxer stats.",
        "I didn't catch that. If you need help, try asking about our memberships, coaches, or beginner equipment.",
        "I am primarily programmed to answer questions about Southpaw Boxing Gym and boxing information. Please let me know if I can help you with those topics."
    ]
    return random.choice(responses)


def fetch_boxer_stats(boxer_name: str) -> str:
    if RAPIDAPI_KEY == "YOUR_API_KEY_HERE":
        return (
            "API KEY NOT SET\n\n"
            "To use live boxer stats, open backend.py and paste "
            "your RapidAPI key into the RAPIDAPI_KEY variable at the top of the file."
        )

    headers = {
        "x-rapidapi-key":  RAPIDAPI_KEY,
        "x-rapidapi-host": RAPIDAPI_HOST,
    }

    try:
        search_url = f"{API_BASE_URL}/boxers"
        params     = {"name": boxer_name}

        response = requests.get(search_url, headers=headers, params=params, timeout=8)

        if response.status_code == 401:
            return "Authentication Error (401)\nYour RapidAPI key appears to be invalid. Please check the backend configuration."
        if response.status_code == 429:
            return "Rate Limit Reached (429)\nYou have hit the request limit. Please wait a moment and try again."
        if response.status_code == 404:
            return f"Boxer Not Found\nCould not find '{boxer_name}' in the database. Please try a more specific name."

        response.raise_for_status()

        data = response.json()

        if not data or (isinstance(data, list) and len(data) == 0):
            return f"No Results\nNo boxer found matching '{boxer_name}'. Please try a different spelling."

        boxer = data[0] if isinstance(data, list) else data

        name       = boxer.get("name",        "N/A")
        alias      = boxer.get("alias",       "N/A")
        nationality= boxer.get("nationality", "N/A")
        stance     = boxer.get("stance",      "N/A")
        division   = boxer.get("division",    "N/A")
        wins       = boxer.get("wins",        "N/A")
        losses     = boxer.get("losses",      "N/A")
        draws      = boxer.get("draws",       "N/A")
        kos        = boxer.get("KOs",         boxer.get("kos", "N/A"))
        height     = boxer.get("height",      "N/A")
        reach      = boxer.get("reach",       "N/A")

        try:
            total = int(wins) + int(losses) + int(draws)
            total_str = str(total)
        except (TypeError, ValueError):
            total_str = "N/A"

        return (
            f"Boxer Stats: {name}\n\n"
            f"Alias: {alias}\n"
            f"Nationality: {nationality}\n"
            f"Division: {division}\n"
            f"Stance: {stance}\n"
            f"Height: {height}\n"
            f"Reach: {reach}\n\n"
            f"Career Record:\n"
            f"Wins: {wins}\n"
            f"Losses: {losses}\n"
            f"Draws: {draws}\n"
            f"KOs: {kos}\n"
            f"Total Fights: {total_str}"
        )

    except requests.exceptions.ConnectionError:
        return "Connection Error\nCould not reach the API. Please check your internet connection."
    except requests.exceptions.Timeout:
        return "Request Timed Out\nThe API took too long to respond. Please try again."
    except requests.exceptions.RequestException as e:
        return f"API Error\nSomething went wrong: {str(e)}"
    except (ValueError, KeyError) as e:
        return f"Data Error\nCould not parse the API response: {str(e)}"


def detect_intent(user_text: str) -> str:
    for intent, pattern_list in PATTERNS.items():
        for pattern in pattern_list:
            if pattern.search(user_text):
                return intent
    return "fallback"


def extract_boxer_name(user_text: str) -> str:
    strip_phrases = [
        r"look\s*up\s*", r"search\s*(for\s*)?", r"find\s*(info(rmation)?\s*(on|about)\s*)?",
        r"(show\s*me\s*)?(the\s*)?stats?\s*(for|on|of|about)\s*",
        r"(career\s*)?record\s*(for|of|on)?\s*",
        r"who\s*is\s*", r"info(rmation)?\s*(on|about)\s*",
        r"boxer\s*", r"fighter\s*",
    ]
    cleaned = user_text.strip()
    for phrase in strip_phrases:
        cleaned = re.sub(phrase, "", cleaned, flags=re.I).strip()

    cleaned = re.sub(r"^[\s\W]+|[\s\W]+$", "", cleaned)

    return cleaned if cleaned else user_text.strip()


SIMPLE_INTENTS = {
    "greeting": reply_greeting,
    "gym_info": reply_gym_info,
    "workout": reply_workout,
    "equipment": reply_equipment,
    "punches": reply_punches,
    "pricing": reply_pricing,
    "coaches": reply_coaches,
    "diet": reply_diet,
    "rules": reply_rules,
    "kids": reply_kids,
    "goodbye": reply_goodbye,
    "smalltalk_how_are_you": reply_smalltalk_how_are_you,
    "smalltalk_identity": reply_smalltalk_identity,
    "smalltalk_motivation": reply_smalltalk_motivation,
    "smalltalk_joke": reply_smalltalk_joke,
    "smalltalk_thanks": reply_smalltalk_thanks,
}

def get_response(user_text: str, state: dict) -> tuple[str, dict]:
    new_state = state.copy()
    text      = user_text.strip()

    #  BOOKING FLOW 
    if state.get("flow") == "booking_name":
        name = text.title()
        new_state["booking_name"] = name
        new_state["flow"]         = "booking_day"
        return reply_booking_ask_day(name), new_state

    if state.get("flow") == "booking_day":
        day  = text
        name = state.get("booking_name", "Champ")
        new_state.pop("flow",         None)
        new_state.pop("booking_name", None)
        return reply_booking_confirm(name, day), new_state

    #  TRIVIA FLOW 
    if state.get("flow") == "trivia_active":
        idx = state.get("trivia_idx", 0)
        score = state.get("trivia_score", 0)
        correct_ans = TRIVIA_QUESTIONS[idx]["ans"]

        if text.lower() == correct_ans:
            reply_prefix = "Correct! 🥊"
            score += 1
        else:
            reply_prefix = f"Incorrect. The right answer was {correct_ans.upper()}."

        idx += 1
        if idx < len(TRIVIA_QUESTIONS):
            new_state["trivia_idx"] = idx
            new_state["trivia_score"] = score
            q = TRIVIA_QUESTIONS[idx]
            opts = "\n".join(q["options"])
            return f"{reply_prefix}\n\nQuestion {idx+1}: {q['q']}\n{opts}\n\n(Reply A, B, or C)", new_state
        else:
            new_state.pop("flow", None)
            new_state.pop("trivia_idx", None)
            new_state.pop("trivia_score", None)
            return f"{reply_prefix}\n\nGame Over! You scored {score} out of {len(TRIVIA_QUESTIONS)}.", new_state

    #  BMR CALCULATOR FLOW 
    if state.get("flow") == "bmr_gender":
        val = text.lower()
        if val not in ["male", "female", "m", "f"]:
            return "Please reply with just 'Male' or 'Female'.", new_state
        new_state["bmr_gender"] = val
        new_state["flow"] = "bmr_age"
        return "Got it. What is your age in years? (e.g., 25)", new_state

    if state.get("flow") == "bmr_age":
        if not text.isdigit():
            return "Please reply with a valid number for your age.", new_state
        new_state["bmr_age"] = int(text)
        new_state["flow"] = "bmr_weight"
        return "Great. What is your current weight in pounds (lbs)?", new_state

    if state.get("flow") == "bmr_weight":
        if not text.isdigit():
            return "Please reply with a valid number for your weight in lbs.", new_state
        new_state["bmr_weight"] = int(text)
        new_state["flow"] = "bmr_height"
        return "Almost done. What is your total height in inches? (e.g., 5'10\" = 70)", new_state

    if state.get("flow") == "bmr_height":
        if not text.isdigit():
            return "Please reply with a valid number for your height in inches.", new_state
        
        # Calculate BMR using MifflinSt Jeor
        gender = state.get("bmr_gender", "m")
        age = state.get("bmr_age", 30)
        weight_lbs = state.get("bmr_weight", 150)
        height_in = int(text)

        weight_kg = weight_lbs * 0.453592
        height_cm = height_in * 2.54

        if gender in ["male", "m"]:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
        else:
            bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

        bmr = int(bmr)
        maint = int(bmr * 1.55) # Moderate activity multiplier
        cut = maint - 500
        bulk = maint + 300

        # Clean up state
        new_state.pop("flow", None)
        for k in ["bmr_gender", "bmr_age", "bmr_weight"]:
            new_state.pop(k, None)

        return (
            f"Here are your estimated daily calorie needs:\n\n"
            f"Basal Metabolic Rate (BMR): {bmr} kcal\n"
            f"Maintenance (Moderate Exercise): {maint} kcal\n"
            f"Cutting Weight: {cut} kcal\n"
            f"Building Muscle: {bulk} kcal\n\n"
            f"(Note: This is an estimate using the Mifflin-St Jeor equation.)"
        ), new_state


    #  BASE INTENT DETECTION 
    intent = detect_intent(text)

    if intent == "trivia":
        new_state["flow"] = "trivia_active"
        new_state["trivia_idx"] = 0
        new_state["trivia_score"] = 0
        q = TRIVIA_QUESTIONS[0]
        opts = "\n".join(q["options"])
        return f"Let's play Boxing Trivia!\n\nQuestion 1: {q['q']}\n{opts}\n\n(Reply A, B, or C)", new_state
        
    if intent == "bmr":
        new_state["flow"] = "bmr_gender"
        return "Let's calculate your BMR and calorie needs.\n\nFirst, what is your gender? (Male/Female)", new_state

    if intent == "booking":
        new_state["flow"] = "booking_name"
        return reply_booking_start(), new_state

    if intent == "boxer_stats":
        boxer_name = extract_boxer_name(text)
        if not boxer_name or len(boxer_name) < 2:
            return (
                "Which boxer would you like stats on?\n\n"
                "You can specify a name, for example: 'stats on Canelo Alvarez'.",
                new_state
            )
        reply = fetch_boxer_stats(boxer_name)
        return reply, new_state

    if intent in SIMPLE_INTENTS:
        return SIMPLE_INTENTS[intent](), new_state

    return reply_fallback(text), new_state