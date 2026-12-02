from flask import Flask, render_template

app = Flask(__name__)

# Sample data for membership plans
membership_plans = [
    {
        'name': 'Basic',
        'price': '$29/month',
        'features': ['Access to gym floor', 'Locker room access', 'Free fitness assessment', 'Open 7 days a week']
    },
    {
        'name': 'Premium',
        'price': '$49/month',
        'features': ['All Basic features', 'Group fitness classes', 'Personal training session (1/month)', 'Sauna access', 'Nutritional guidance']
    },
    {
        'name': 'Elite',
        'price': '$79/month',
        'features': ['All Premium features', 'Unlimited personal training', 'Priority class booking', 'Guest passes (5/month)', 'Massage therapy (2/month)']
    }
]

# Sample data for gym highlights
gym_highlights = [
    'State-of-the-art equipment',
    'Certified personal trainers',
    '24/7 access for members',
    'Clean and spacious facilities'
]

# Sample team members
team_members = [
    {'name': 'John Smith', 'role': 'Head Trainer',
        'specialty': 'Strength & Conditioning'},
    {'name': 'Sarah Johnson', 'role': 'Yoga Instructor',
        'specialty': 'Mindfulness & Flexibility'},
    {'name': 'Mike Davis', 'role': 'Nutrition Specialist', 'specialty': 'Diet Planning'}
]


@app.route('/')
def home():
    return render_template('home.html', highlights=gym_highlights)


@app.route('/about')
def about():
    return render_template('about.html', team=team_members)


@app.route('/membership')
def membership():
    return render_template('membership.html', plans=membership_plans)


if __name__ == '__main__':
    app.run(debug=True)
