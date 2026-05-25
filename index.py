from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer, ChatterBotCorpusTrainer 
from flask import Flask, render_template, request

app = Flask(__name__)

# Initialize ChatterBot
bot = ChatBot("ChatAI", read_only=False, logic_adapters=[
    {
        "import_path": "chatterbot.logic.BestMatch",
        "default_response": "I am not sure about that specific query. As your Rafyn Fitness Coach, I can help you with workout splits, chest exercises, muscle building, fat loss, protein breakfast ideas, hydration, or back pain stretches!",
        "maximum_similarity_threshold": 0.7
    }
])

# Custom Fitness-specific responses dictionary for instant fallback matching
FITNESS_RESPONSES = {
    ("3-day", "3 day"): """Here is a classic 3-day Push-Pull-Legs (PPL) split for building strength and muscle:

- **Day 1: Push** (Chest, Shoulders, Triceps)
  * Bench Press (3 sets x 8-10 reps)
  * Overhead Press (3 sets x 8-10 reps)
  * Incline Dumbbell Flyes (3 sets x 12 reps)
  * Triceps Pushdowns (3 sets x 12-15 reps)
- **Day 2: Pull** (Back, Biceps)
  * Barbell or Dumbbell Rows (3 sets x 8-10 reps)
  * Lat Pulldowns or Pull-ups (3 sets x 8-12 reps)
  * Face Pulls (3 sets x 15 reps)
  * Bicep Dumbbell Curls (3 sets x 12 reps)
- **Day 3: Legs & Abs** (Quads, Hamstrings, Calves)
  * Barbell Squats (3 sets x 6-8 reps)
  * Romanian Deadlifts (3 sets x 8-10 reps)
  * Leg Press (3 sets x 10-12 reps)
  * Hanging Leg Raises (3 sets x 15 reps)

Make sure to rest at least 1 day between workouts!""",

    ("4-day", "4 day"): """Here is an effective 4-day Upper/Lower split, perfect for intermediate lifters:

- **Day 1: Upper Body A** (Chest & Back focus)
  * Flat Bench Press, Bent-over Rows, Incline Dumbbell Press, Lat Pulldowns, Lateral Raises.
- **Day 2: Lower Body A** (Quad & Squat focus)
  * Barbell Squats, Leg Press, Leg Extensions, Calf Raises, Plank.
- **Day 3: Active Rest / Cardio** (Walking or light jog)
- **Day 4: Upper Body B** (Shoulder & Arms focus)
  * Overhead Dumbbell Press, Pull-ups, Cable Chest Flyes, Face Pulls, Bicep Curls, Tricep Dips.
- **Day 5: Lower Body B** (Hamstring & Posterior focus)
  * Romanian Deadlifts, Lying Leg Curls, Dumbbell Lunges, Standing Calf Raises, Ab Rollouts.
- **Day 6 & 7: Rest & Recovery**""",

    ("workout split", "workout plan", "training program", "workout routine"): """Here is a classic 3-day Push-Pull-Legs (PPL) split for building strength and muscle:

- **Day 1: Push** (Chest, Shoulders, Triceps)
  * Bench Press (3 sets x 8-10 reps)
  * Overhead Press (3 sets x 8-10 reps)
  * Incline Dumbbell Flyes (3 sets x 12 reps)
  * Triceps Pushdowns (3 sets x 12-15 reps)
- **Day 2: Pull** (Back, Biceps)
  * Barbell or Dumbbell Rows (3 sets x 8-10 reps)
  * Lat Pulldowns or Pull-ups (3 sets x 8-12 reps)
  * Face Pulls (3 sets x 15 reps)
  * Bicep Dumbbell Curls (3 sets x 12 reps)
- **Day 3: Legs & Abs** (Quads, Hamstrings, Calves)
  * Barbell Squats (3 sets x 6-8 reps)
  * Romanian Deadlifts (3 sets x 8-10 reps)
  * Leg Press (3 sets x 10-12 reps)
  * Hanging Leg Raises (3 sets x 15 reps)

Make sure to rest at least 1 day between workouts!""",

    ("build muscle", "muscle building", "hypertrophy", "gain muscle"): """To build muscle effectively, focus on these three core principles:

1. **Progressive Overload**: Consistently increase the weight, reps, or volume in your workouts over time to force your muscles to adapt.
2. **Caloric Surplus**: Consume slightly more calories than your body burns (usually 200-500 calories above your maintenance TDEE) to provide energy for muscle growth.
3. **High Protein Intake**: Eat 1.6 to 2.2 grams of protein per kilogram of body weight (0.8-1g per pound) daily to repair and build muscle tissue.
4. **Recovery**: Prioritize 7-8 hours of sleep per night, as muscles grow during rest, not during workouts.""",

    ("chest exercise", "chest workout", "chest routine"): """For building a strong, defined chest, include these top exercises in your routine:
1. **Flat Barbell Bench Press** (Excellent for general chest mass and strength)
2. **Incline Dumbbell Press** (Targets the upper chest for a full look)
3. **Weighted Chest Dips** (Hits the lower pectorals and triceps)
4. **Cable Crossover / Flyes** (Maintains constant tension on the chest muscles)
5. **Push-ups** (Great bodyweight exercise to finish and pump the muscle)""",

    ("lose fat", "fat loss", "lose weight", "weight loss", "cutting"): """To lose fat, you must establish a **caloric deficit** (burning more calories than you consume):

1. **Caloric Deficit**: Calculate your TDEE (Total Daily Energy Expenditure) and subtract 300 to 500 calories.
2. **High Protein**: Keep your protein intake high (around 2.0g per kg of bodyweight) to preserve muscle mass while losing weight.
3. **Resistance Training**: Continue lifting weights. This signals to your body that it needs to keep muscle and burn fat instead.
4. **NEAT & Cardio**: Increase daily steps (aim for 8k-10k) and add 2-3 sessions of moderate cardio per week.""",

    ("breakfast", "protein breakfast", "high protein breakfast", "high-protein breakfast"): """Here are 5 delicious and high-protein breakfast ideas to fuel your day:

1. **Greek Yogurt Power Bowl**: 200g of non-fat Greek yogurt, 1 scoop of protein powder, a handful of berries, and 1 tbsp of chia seeds (Approx. 35g protein).
2. **Ultimate Scrambled Eggs**: 3 whole eggs + 3 egg whites scrambled with spinach and cherry tomatoes, served on a slice of sprouted whole grain toast (Approx. 32g protein).
3. **Protein Oatmeal (Proats)**: Cook 50g of rolled oats in water or almond milk. Stir in 1 scoop of whey protein powder *after* cooking. Top with 1 tbsp peanut butter and sliced banana (Approx. 35g protein).
4. **Cottage Cheese & Avocado Toast**: 150g of cottage cheese spread over 2 slices of whole-wheat toast, topped with sliced avocado, chili flakes, and black pepper (Approx. 24g protein).
5. **Quick Muscle Smoothie**: Blend 1 scoop whey protein, 1 cup unsweetened almond milk, 1 frozen banana, 1 tbsp peanut butter, and a handful of spinach (Approx. 30g protein).""",

    ("back pain", "lower back pain", "stretch", "stretching"): """To help relieve lower back tightness and pain, try these gentle stretching exercises daily:

1. **Child's Pose**: Kneel on the floor, sit back on your heels, and reach your arms forward on the floor. Hold for 30-60 seconds.
2. **Cat-Cow Stretch**: On hands and knees, alternate between arching your back toward the ceiling (Cat) and letting your belly sag toward the floor (Cow). Do 10-15 reps.
3. **Knee-to-Chest Stretch**: Lie on your back, pull one knee up to your chest, and hold for 30 seconds. Repeat with the other leg.
4. **Piriformis Stretch**: Lie on your back, cross one ankle over the opposite knee, and pull the bottom leg toward your chest. Hold for 30 seconds per side.

*Caution: If you experience sharp or worsening pain, stop immediately and consult a doctor.*""",

    ("water", "hydrate", "hydration", "drink"): """Daily hydration is critical for athletic performance. Here are the recommendations:

- **Baseline**: Aim for **3 to 4 liters (100-130 oz)** of water per day for active individuals.
- **Before Workout**: Drink about 500ml (17 oz) of water 2 hours before exercise.
- **During Workout**: Sip on 200-300ml (7-10 oz) of water every 15-20 minutes of training.
- **After Workout**: Drink 500-750ml (17-25 oz) of water for every pound of sweat lost during the workout.""",

    ("who are you", "your name", "who is this"): "I am Rafyn Fitness Bot, your digital personal trainer. I am here to help you design customized workout routines, calculate your caloric needs, suggest high-protein meal plans, and guide you on proper form and recovery.",

    ("what can you do", "features", "help me with"): "I can design personalized workout plans (3-day, 4-day, 5-day splits), provide healthy diet suggestions, recommend stretching routines for recovery, and answer any exercise-related questions you have!",
}

# Helper function to find custom responses
def get_custom_fitness_response(msg):
    if not msg:
        return None
    msg_lower = msg.lower()
    for keys, response in FITNESS_RESPONSES.items():
        if isinstance(keys, tuple):
            for key in keys:
                if key in msg_lower:
                    return response
        else:
            if keys in msg_lower:
                return response
    return None

# Training Dialogues
fitness_training_data = [
    "hi",
    "Hello! I am Rafyn Fitness Bot, your AI personal trainer. Ready to crush your fitness goals? What kind of workout or nutrition advice do you need today?",
    "hello",
    "Hi there! I am Rafyn Fitness Bot. How can I help you with your training or diet today?",
    "who are you",
    "I am Rafyn Fitness Bot, your digital personal trainer. I am here to help you design customized workout routines, calculate your caloric needs, suggest high-protein meal plans, and guide you on proper form and recovery.",
    "what can you do",
    "I can design personalized workout plans (3-day, 4-day, 5-day splits), provide healthy diet suggestions, recommend stretching routines for recovery, and answer any exercise-related questions you have!",
    "create a 3-day workout split",
    "Here is a classic 3-day Push-Pull-Legs (PPL) split for building strength and muscle:\n\n- **Day 1: Push** (Chest, Shoulders, Triceps)\n- **Day 2: Pull** (Back, Biceps)\n- **Day 3: Legs & Abs** (Quads, Hamstrings, Calves)\n\nMake sure to rest at least 1 day between workouts!",
    "create a 4-day workout split",
    "Here is an effective 4-day Upper/Lower split, perfect for intermediate lifters:\n\n- **Day 1: Upper Body A** (Chest & Back)\n- **Day 2: Lower Body A** (Quads & Squat)\n- **Day 3: Rest**\n- **Day 4: Upper Body B** (Shoulders & Arms)\n- **Day 5: Lower Body B** (Hamstring & Deadlift)",
    "how do i build muscle",
    "To build muscle effectively, focus on progressive overload, eat in a slight caloric surplus, get 1.6 to 2.2 grams of protein per kilogram of body weight, and sleep 7-8 hours a night.",
    "best chest exercises",
    "The best exercises for chest development are Barbell Bench Press, Incline Dumbbell Press, Weighted Dips, and Cable Flyes.",
    "how to lose fat",
    "To lose fat, consume 300-500 calories below your TDEE, eat high protein, do resistance training to retain muscle, and increase your daily steps (NEAT).",
    "give me 5 high-protein breakfast ideas",
    "High protein breakfasts: 1. Greek yogurt bowl. 2. Egg white scramble. 3. Protein oatmeal. 4. Cottage cheese on toast. 5. Whey protein smoothie.",
    "what are the best stretching exercises for lower back pain",
    "To relieve lower back pain, perform Child's Pose, Cat-Cow Stretch, Knee-to-Chest Stretch, and Piriformis Stretch daily.",
    "how much water should i drink daily when working out",
    "Aim for 3 to 4 liters daily. Consume 500ml before, 250ml every 15 mins during, and 500ml+ after training."
]

# Train the ChatterBot
list_trainer = ListTrainer(bot)
list_trainer.train(fitness_training_data)

# (Optional) Disable heavy corpus training to speed up startup on reloads
# trainer = ChatterBotCorpusTrainer(bot)
# trainer.train("chatterbot.corpus.english")

@app.route("/")
def main():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    userText = request.args.get('msg')
    if not userText:
        return "Please provide a message.", 400
    
    # 1. Try to find a custom response based on keywords
    custom_response = get_custom_fitness_response(userText)
    if custom_response:
        return custom_response
        
    # 2. Fallback to ChatterBot matching
    return str(bot.get_response(userText))

if __name__ == "__main__":
    app.run(debug=True)