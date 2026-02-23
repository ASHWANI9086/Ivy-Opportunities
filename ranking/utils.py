# ranking/utils.py
from users.models import User

def calculate_incoscore(user):
    score = 0
    score += 5 * user.hackathons.count()
    score += 3 * user.internships.count()
    score += 4 * user.research_papers.count()
    score += 2 * user.competition_results.count()
    return score

def leaderboard():
    users = User.objects.all()
    return sorted(users, key=calculate_incoscore, reverse=True)