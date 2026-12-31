# Local exercise. Fake clock is fixed at noon. The outbox is the entire delivery surface.
rows = [('East','a'), ('West','b'), ('East','c')]
members = {'Mia':'East', 'Jo':'West'}
outbox = []
def current_rows(person):
    if person not in members:
        return None
    return [item for org,item in rows if org == members[person]]
