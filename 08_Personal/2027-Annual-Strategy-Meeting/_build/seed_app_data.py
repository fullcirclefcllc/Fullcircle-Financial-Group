import json, random
random.seed(1)
u=lambda: ''.join(random.choice('abcdefghijkmnpqrstuvwxyz23456789') for _ in range(8))
kids=[{"id":u(),"name":n,"age":a,"annual":24920,"years":4,"infl":4,"cover":100,"saved":s,"ret":6} for n,a,s in [("Child 1",14,5000),("Child 2",10,2000),("Child 3",6,0)]]
funds=[{"id":u(),"name":"Emergency Fund (6 months)","kind":"emergency","date":"2027-12-31","start":10000,"monthly":1000},
 {"id":u(),"name":"2027 Travel Fund","kind":"travel","date":"2027-11-01","start":0,"monthly":800},
 {"id":u(),"name":"Wedding Fund","kind":"wedding","date":"2027-10-16","start":0,"monthly":1200}]
funds+=[{"id":u(),"name":"College – "+k["name"],"kind":"kid:"+k["id"],"date":f"{2027+18-k['age']}-08-01","start":k["saved"],"monthly":m} for k,m in zip(kids,[300,300,200])]
funds+=[{"id":u(),"name":"Home Down Payment","kind":"custom","target":50000,"date":"2028-12-31","start":0,"monthly":500},
 {"id":u(),"name":"Vehicle Fund","kind":"custom","target":15000,"date":"2027-12-31","start":0,"monthly":300}]
F={f["name"]:f["id"] for f in funds}
G=lambda area,goal,owner,measure,target,qtr,nxt,link="",status="Not Started":{"id":u(),"area":area,"goal":goal,"owner":owner,"measure":measure,"start":0,"target":target,"current":0,"link":link,"qtr":qtr,"status":status,"next":nxt}
goals=[G("Financial","Fully fund our emergency fund","Both","$ saved",0,"Q4","Automate a payday transfer","fund:"+F["Emergency Fund (6 months)"],"On Track"),
 G("Financial","Pay off consumer debt","Both","$ paid off",15000,"Q3","List every balance & rate"),
 G("Financial","Increase net worth by $100K","Both","$ increase",100000,"Q4","Build a net-worth statement"),
 G("Financial","Max out retirement contributions","Both","$ contributed",23500,"Q4","Confirm 2027 limits with CPA"),
 G("Spiritual","Read through the Bible together","Both","chapters",1189,"Q4","Pick a reading plan"),
 G("Spiritual","Weekly couples devotional & prayer","Both","weeks",48,"Q4","Set a standing time"),
 G("Spiritual","Tithe faithfully every month","Both","months",12,"Q4","Auto-give on payday","tithe","On Track"),
 G("Spiritual","Serve together at church / community","Both","hours",50,"Q4","Choose a ministry"),
 G("Marriage & Relationship","Weekly date night","Both","date nights",48,"Q4","Calendar them now"),
 G("Marriage & Relationship","Hold all 4 quarterly check-ins","Both","check-ins",4,"Q4","Dates are on the calendar","checkins","On Track"),
 G("Family & Kids","Monthly family day / outing","Both","outings",12,"Q4","Rotate who picks"),
 G("Family & Kids","Plan & fund the wedding","Both","$ saved",0,"Q3","Set budget on Wedding tab","fund:"+F["Wedding Fund"]),
 G("Travel & Adventure","Take every trip we planned","Both","trips",0,"Q4","Book the first trip","trips","On Track"),
 G("Travel & Adventure","Pay cash for all travel","Both","$ saved",0,"Q4","Start the travel transfer","fund:"+F["2027 Travel Fund"]),
 G("Health & Wellness","Breyon: work out 3× per week","Breyon","workouts",150,"Q4","Pick days & times"),
 G("Health & Wellness","Ronica: work out 3× per week","Ronica","workouts",150,"Q4","Pick days & times"),
 G("Health & Wellness","Annual physicals & wellness checks","Both","appointments",2,"Q1","Book both appointments"),
 G("Career & Business","FCFG 2027 revenue goal","Breyon","$ revenue",500000,"Q4","Set quarterly targets"),
 G("Career & Business","Ronica's career / business goal","Ronica","(define)",1,"Q4","Ronica to define"),
 G("Career & Business","Add one new income stream","Both","streams",1,"Q3","Brainstorm 3 options"),
 G("Personal – P1","Read 24 books","Breyon","books",24,"Q4","Build the reading list"),
 G("Personal – P1","Breyon's personal goal #2","Breyon","(define)",1,"Q4","Breyon to define"),
 G("Personal – P2","Ronica's personal goal #1","Ronica","(define)",1,"Q4","Ronica to define"),
 G("Personal – P2","Ronica's personal goal #2","Ronica","(define)",1,"Q4","Ronica to define"),
 G("Giving & Legacy","Finalize estate plan (wills, trust, POA)","Both","documents",4,"Q2","Book estate attorney"),
 G("Giving & Legacy","Review life insurance coverage","Both","reviews",1,"Q1","Run a needs analysis"),
 G("Giving & Legacy","Give to a cause we care about","Both","$ given",5000,"Q4","Choose the cause")]
L=lambda c,n,w,a:{"id":u(),"cat":c,"name":n,"who":w,"amt":a}
budget={"income":[L("Breyon Income","Owner pay / salary","Breyon",12000),L("Ronica Income","Take-home pay","Ronica",6500),L("Business Profit / Distributions","FCFG profit distributions","Breyon",3000),L("Commissions & Bonuses","Insurance commissions, bonuses","Both",1500)],
 "lines":[L("Giving & Tithe","Offerings, missions & charity","Both",200),L("Savings & Investing","Retirement (Solo 401k / IRA)","Both",1500),L("Savings & Investing","IUL / cash-value life premium","Breyon",500),
 L("Taxes Set-Aside","Quarterly estimated taxes","Breyon",2500),L("Housing","Mortgage / rent","Both",3200),L("Housing","Home maintenance & HOA","Both",250),L("Utilities & Phone","Electric, water, gas, internet, phones","Both",650),
 L("Transportation","Car payments","Both",750),L("Transportation","Gas, maintenance, tolls","Both",400),L("Groceries","Groceries & household","Ronica",1300),L("Dining & Date Nights","Dining out & date nights","Both",600),
 L("Insurance","Health insurance","Both",900),L("Insurance","Auto & home insurance","Both",380),L("Insurance","Term / whole life premiums","Both",250),L("Debt Payments","Credit cards & loans","Both",500),
 L("Kids & Family","School, activities, childcare","Both",700),L("Health & Fitness","Gym, wellness, medical","Both",250),L("Personal Spending","Breyon – personal (no questions asked)","Breyon",300),
 L("Personal Spending","Ronica – personal (no questions asked)","Ronica",300),L("Subscriptions","Streaming, apps, memberships","Both",150),L("Gifts & Celebrations","Birthdays, holidays, gifts","Both",250),L("Miscellaneous","Buffer for the unexpected","Both",270)]}
T=lambda n,d,t,w,s,e,c,st:{"id":u(),"name":n,"dest":d,"type":t,"who":w,"start":s,"end":e,"flights":c[0],"lodging":c[1],"food":c[2],"fun":c[3],"other":c[4],"status":st}
trips={"items":[T("Anniversary Getaway","TBD – couples resort","Couple","Both","2027-05-14","2027-05-18",[1200,2000,800,500,200],"Planning"),
 T("Family Summer Vacation","TBD","Family","Family","2027-07-10","2027-07-17",[3000,3500,1500,1200,900],"Dreaming"),
 T("Spiritual Retreat / Conference","TBD","Spiritual / Retreat","Both","2027-09-09","2027-09-12",[800,900,400,300,350],"Dreaming"),
 T("Holiday Travel – Family","TBD","Family","Family","2027-12-22","2027-12-27",[2500,1500,600,300,300],"Dreaming")]}
E=lambda d,n,c,w:{"id":u(),"date":d,"name":n,"cat":c,"who":w}
events={"items":[E("2027-01-01","New Year — kick off our 2027 plan","Family","Both"),E("2027-01-15","Q4 2026 estimated tax payment due","Financial","Breyon"),
 E("2027-03-28","Easter Sunday","Spiritual","Family"),E("2027-04-15","Tax Day + Q1 estimated taxes due","Financial","Breyon"),E("2027-05-09","Mother's Day","Family","Family"),
 E("2027-06-15","Q2 estimated taxes due","Financial","Breyon"),E("2027-06-20","Father's Day","Family","Family"),E("2027-09-15","Q3 estimated taxes due","Financial","Breyon"),
 E("2027-11-25","Thanksgiving","Family","Family"),E("2027-12-25","Christmas","Spiritual","Family"),
 E("","Our anniversary — add the date","Birthday / Anniversary","Both"),E("","Breyon's birthday — add the date","Birthday / Anniversary","Breyon"),E("","Ronica's birthday — add the date","Birthday / Anniversary","Ronica"),E("","Kids' birthdays — add a row each","Birthday / Anniversary","Family")]}
W=lambda n,p:{"id":u(),"name":n,"pct":p}
wedding={"name":"Wedding / Celebration (name it)","date":"2027-10-16","guests":120,"budget":35000,"share":100,
 "cats":[W("Venue & Rentals",30),W("Catering & Bar",25),W("Photography & Video",12),W("Attire & Beauty",8),W("Flowers & Decor",8),W("Music / DJ / Band",6),W("Rings & Jewelry",4),W("Invitations & Stationery",2),W("Officiant & Ceremony",1),W("Transportation",1),W("Favors & Gifts",1),W("Contingency",2)],
 "tasks":[{"id":u(),"name":n,"months":m,"who":"Both","done":False} for n,m in [("Set budget, vision & guest list",12),("Book venue",12),("Book photographer / videographer",10),("Book caterer",9),("Shop for attire",9),("Send save-the-dates",8),("Book music / DJ",8),("Florist & decor",6),("Send invitations",3),("Final headcount to caterer",1),("Final vendor payments",0)]]}
seed={"settings":{"p1":"Breyon","p2":"Ronica","year":2027,"tithe":10},"goals":{"items":goals},"budget":budget,"funds":{"items":funds},"trips":trips,"events":events,"kids":{"items":kids},"wedding":wedding,
 "checkins":{"q":[{"date":d,"done":False} for d in ["2027-03-27","2027-06-26","2027-09-25","2027-12-18"]]},"meeting":{"a":{},"wheel":{}}}
json.dump(seed,open("seed.json","w"),ensure_ascii=False)
print(len(json.dumps(seed)))
