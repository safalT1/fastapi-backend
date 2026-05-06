"""pagination is a technique used to divide a large dataset into smaller,
    more manageable chunks or pages."""

"""pagination avoid sending too much data at once..

Topic :pagination API design
run: uvicorn F_pagination:app --reload
"""

from fastapi import FastAPI
app = FastAPI()

# fake data
fake_users = [
    {"id": 1, "name": "user 1"},
    {"id": 2, "name": "user 2"},
    {"id": 3, "name": "user 3"},
    {"id": 4, "name": "user 4"},
    {"id": 5, "name": "user 5"},
    {"id": 6, "name": "user 6"},
    {"id": 7, "name": "user 7"},
    {"id": 8, "name": "user 8"},
    {"id": 9, "name": "user 9"},
    {"id": 10, "name": "user 10"},
    {"id": 11, "name": "user 11"},
    {"id": 12, "name": "user 12"},
]

#------------------------------------------------
# pagination API
#------------------------------------------------

@app.get("/users/")
def get_users(limit: int = 1, skip: int = 0):

    """limit: number of items to return
       skip: number of items to skip"""

 # slice the fake_users list based on limit and skip
    paginated_users = fake_users[skip : skip + limit]
                     #fake_users[start : end]
    return {
        "total": len(fake_users),  # total number of users
        "limit": limit,            # number of users returned
        "skip": skip,              # number of users skipped
        "data": paginated_users    # the paginated users
    }