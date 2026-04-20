from datetime import datetime, timedelta, timezone
from database import SessionLocal
from models import Post

def seed_blog_posts():
    db = SessionLocal()
    
    posts_data = [
        {
            "title": "The 1,000,000 Mile Club: My P1800 Journey",
            "content": "Regular oil changes and genuine parts made the difference. It's not just a car; it's a member of the family.",
            "user_id": 1
        },
        {
            "title": "Review: Polestar Engineered Optimization on the V60",
            "content": "The power delivery is much smoother now. The mid-range torque is where you really feel the Polestar magic.",
            "user_id": 2
        },
        {
            "title": "Winter Driving Tips for the Swedish Tundra",
            "content": "Always carry a shovel and sand. Even with AWD, ice is ice. Volvo's heated seats are a lifesaver.",
            "user_id": 1
        },
        {
            "title": "Why the 850 Estate is the Ultimate Sleeper",
            "content": "People underestimate the 'Flying Brick' wagon. Then the turbo kicks in, and they're staring at my taillights.",
            "user_id": 1
        },
        {
            "title": "Exploring the EX90's LiDAR: Is it worth it?",
            "content": "Safety has always been Volvo's DNA. The new sensor suite feels like having a second pair of eyes.",
            "user_id": 1
        },
        {
            "title": "Converting my 740 Turbo into a Drift Missile",
            "content": "Stripped the interior, added a roll cage, and welded the diff. The brick is ready to go sideways!",
            "user_id": 2
        },
        {
            "title": "The Best Roof Racks for a Weekend at the Lake",
            "content": "Fits two kayaks and a mountain bike without breaking a sweat. The integrated rails are rock solid.",
            "user_id": 2
        },
        {
            "title": "Volvo Amazon: The Most Beautiful Car Ever Built?",
            "content": "Every time I park it, I have to look back. Those curves from the 1960s are truly timeless.",
            "user_id": 1
        },
        {
            "title": "Managing Range Anxiety in the C40 Recharge",
            "content": "Planned my route around high-speed chargers. The 10% to 80% charge time was actually faster than expected.",
            "user_id": 2
        },
        {
            "title": "Hidden 'Easter Eggs' in the Sensus System",
            "content": "Did you know holding the unlock button rolls down all windows? Perfect for those hot summer days.",
            "user_id": 2
        }
    ]

    for data in posts_data:
        post = Post(**data)
        db.add(post)
    
    db.commit()
    db.close()
    print("Successfully seeded 10  Volvo posts!")

if __name__ == "__main__":
    seed_blog_posts()


