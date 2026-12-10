from flask import Flask, render_template, request, redirect

app = Flask(__name__)

teams = []

@app.route('/')
def home():
    return render_template('index.html', teams=teams)


@app.route('/add', methods=['POST'])
def add():

    team_name = request.form.get('name')
    sport_name = request.form.get('sport')
    member_count = request.form.get('member_count')
    members = request.form.getlist('members')

    if team_name and sport_name and member_count and members:
        teams.append({
            'id': len(teams) + 1,
            'team_name': team_name,
            'sport_name': sport_name,
            'member_count': len(members),
            'members': members
        })

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)