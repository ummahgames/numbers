from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Store the current number and score
game_state = {
    'current_number': None,
    'score': 0
}

@app.route('/')
def index():
    return render_template('index.html', score=game_state['score'])

@app.route('/new-number')
def new_number():
    game_state['current_number'] = random.randint(1, 100)
    return jsonify({'number': game_state['current_number']})

@app.route('/check/<int:guess>')
def check_guess(guess):
    if game_state['current_number'] is None:
        return jsonify({'error': 'No number generated yet'})
    
    # For kids, we want them to say the exact number shown
    is_correct = guess == game_state['current_number']
    if is_correct:
        game_state['score'] += 1  # Simplified scoring for kids
    
    return jsonify({
        'correct': is_correct,
        'score': game_state['score']
    })

if __name__ == '__main__':
    app.run(debug=True) 