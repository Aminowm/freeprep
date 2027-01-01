"""IELTS recordings that are put together by rules: plans of a place, and lists to match. The answers follow from the same data."""
import random
EN7 = ["first on the left", "second on the left", "third on the left", "first on the right", "second on the right", "third on the right", "at the far end"]
RU7 = ["первое слева", "второе слева", "третье слева", "первое справа", "второе справа", "третье справа", "в самом конце"]
UP = lambda s: s[0].upper() + s[1:]
# place | who speaks | the way | opening sentence | buildings
PLANS = [
 ("A new campus", "path", "Welcome to the campus. I'd like to explain where the most important buildings are. We are standing at the main gate, and the main path runs straight ahead of us.", "library,sports hall,canteen,medical centre,language centre,bookshop,student office,theatre,science building,bank,computer centre,art studio"),
 ("An open-air museum", "path", "Good morning, and welcome to the museum village. Before you walk round on your own, let me tell you where the houses are. We are at the entrance, and the village street begins right in front of us.", "bakery,school,farmhouse,blacksmith's shop,weaver's house,windmill,church,post office,fisherman's hut,toy museum,shoemaker's shop,village shop"),
 ("The new shopping centre", "hall", "Ladies and gentlemen, our shopping centre has been rebuilt, so let me help you to find your way. You are standing at the entrance, and the main hall lies straight ahead of you.", "shoe shop,chemist's,toy shop,bookshop,café,supermarket,hairdresser's,flower shop,travel agency,electrical shop,bakery,sports shop"),
 ("The wildlife park", "path", "Hello, everybody, and welcome to the wildlife park. Here is a short description of the way. We are at the ticket office, and the main path goes straight ahead from here.", "bird house,monkey island,butterfly garden,bear forest,children's farm,penguin pool,insect house,picnic area,owl tower,otter pond,reptile house,deer field"),
 ("A holiday village", "road", "Welcome to the holiday village. I hope you had a pleasant journey. Let me tell you where everything is. We are at the gate, and the main road runs straight ahead.", "swimming pool,tennis court,restaurant,shop,laundry,games room,bicycle hire,playground,doctor's office,cinema,barbecue area,fitness room"),
 ("The festival ground", "path", "Thank you for coming to this year's festival. There is a lot to see, so please listen for a moment. You are at the main entrance, and the wide path in front of you leads through the whole area.", "main stage,food market,craft tent,children's theatre,first-aid point,information desk,poetry tent,dance floor,lost property office,photo exhibition,music shop,tea tent"),
]
MARKS = [("fountain", "bridge"), ("big old oak tree", "statue"), ("clock", "row of benches"), ("flower bed", "telephone box")]
def plan_talk(R, theme=None):
    """A speech about seven places and where each of them is. Every sentence uses only places that were named before it."""
    title, way, start, names = theme or R.choice(PLANS); m1, m2 = R.choice(MARKS); at = dict(enumerate(R.sample(names.split(","), 7)))   # 0-2 left, 3-5 right, 6 end
    other = lambda i: (i + 3) % 6; side = lambda i: "left" if i < 3 else "right"; said, out = set(), []
    def say(i):
        n = f"the {at[i]}"; row = i % 3; c = []
        if i == 6: c += [f"If you follow the {way} to the very end, you will see {n} in front of you.", f"Right at the end of the {way}, where you cannot go any further, is {n}."]
        else:
            if row == 0: c += [f"As soon as you come in, {n} is on your {side(i)}.", f"The first thing that you will see on your {side(i)} is {n}."]
            if row == 1: c += [f"When you have passed the {m1}, look to your {side(i)}: that is {n}.", f"Between the {m1} and the {m2}, on the {side(i)}, you will find {n}."]
            if row == 2: c += [f"Beyond the {m2}, on the {side(i)}, there is {n}."]
            if other(i) in said: c = [f"Directly opposite the {at[other(i)]} is {n}.", f"{UP(n)} faces the {at[other(i)]} on the other side of the {way}."]
            if row and i - 1 in said and (other(i) not in said or R.random() < .5): c = [f"The next building after the {at[i - 1]}, on the same side, is {n}.", f"Go past the {at[i - 1]}, stay on the same side, and you will come to {n}."]
            if row == 1 and i - 1 in said and i + 1 in said: c = [f"{UP(n)} stands between the {at[i - 1]} and the {at[i + 1]}."]
        said.add(i); out.append((i, R.choice(c)))
    order = R.choice([[0, 3, 1, 4, 5, 2, 6], [3, 0, 1, 2, 4, 5, 6], [0, 2, 1, 4, 3, 5, 6], [6, 3, 5, 4, 0, 1, 2], [4, 1, 0, 3, 6, 2, 5], [3, 4, 0, 1, 6, 5, 2]])
    for i in order: say(i)
    last = R.choice(["That's all you need to know for now.", "If you get lost, just ask one of us.", "And now, enjoy your visit."])
    intro = f"{start} There are three places on each side and one at the far end. After the first pair there is a {m1}, and after the second pair there is a {m2}."
    intro = intro.replace("a old", "an old"); talk = [intro] + [s for _, s in out] + [last]
    task = f"Where is each place? There are three places on each side of the {way} and one at the far end. You come from the entrance."
    return title, talk, task, [(UP(f"the {at[i]}"), i, s) for i, s in out]
# title | opening | task | items | option = two ways of saying it aloud
LISTS = [
 ("Walks in the national park", "Now a few words about the walks that start here. All of them are marked with coloured signs.", "What does the guide say about each walk?",
  "the Lake Walk,the Forest Walk,the Ridge Walk,the Waterfall Walk,the River Walk,the Old Mine Walk,the Valley Walk", [
  ("It is suitable for wheelchairs", "{X} has a smooth surface all the way, so you can do it in a wheelchair.", "If somebody in your group uses a wheelchair, I recommend {x}."),
  ("It is closed at the moment", "I'm afraid you cannot do {x} this week, because a bridge is being repaired.", "{X} will not be open again until next month."),
  ("It is the longest", "No other walk here takes as many hours as {x}.", "For {x} you need a whole day, more than for any other."),
  ("It is crowded at weekends", "On Saturdays and Sundays half the city seems to be on {x}, so go there on a weekday.", "{X} is lovely, but at the weekend you will meet hundreds of people."),
  ("It can be slippery", "Please wear good boots on {x}, because the stones are often wet.", "After rain it is easy to fall on {x}, so be careful."),
  ("It has the best view", "From the top of {x} you can see three countries on a clear day.", "Nowhere else will you take such good photographs of the mountains as on {x}."),
  ("It requires a guide", "You are not allowed to do {x} alone. One of our staff has to go with you.", "{X} can only be done in a group that is led by one of us.")]),
 ("Evening classes", "Let me say something about the individual classes this term.", "What is said about each class?",
  "the pottery class,the yoga class,the cooking class,the chess club,the Italian class,the photography class,the choir", [
  ("It is already full", "There isn't a single place left in {x}, I'm sorry to say.", "For {x} we can only put you on the waiting list."),
  ("It has a new teacher", "{X} will be taught by somebody who joined us last month.", "The person who used to run {x} has retired, and we have found an excellent replacement."),
  ("It costs nothing", "You don't have to pay anything for {x}.", "Thanks to a gift from a local company, {x} is free of charge."),
  ("It takes place outside the college", "For {x} you'll have to go to another building, in the town centre.", "{X} doesn't meet here but in the hall next to the station."),
  ("It starts later than planned", "The first meeting of {x} has been put off until next month.", "{X} should have begun this week, but we need two more weeks to get ready."),
  ("It is for beginners only", "If you have any experience, {x} is not for you. It's meant for people who are just starting.", "{X} assumes that you know nothing at all about the subject."),
  ("It ends with an exam", "At the end of {x} there's a test, and you can get a certificate.", "Those who take {x} can sit an examination in June.")]),
 ("Places to eat", "You'll probably want to know where to eat, so here are some of the places near the hotel.", "What is the speaker's comment on each place?",
  "the Blue Door,the Garden Room,Pepper's,the Harbour Café,the Green Plate,Mario's,the Old Kitchen", [
  ("It has excellent service", "The waiters at {x} are the friendliest in town.", "At {x} they remember your name after the first visit."),
  ("It is good for large groups", "If there are more than ten of you, go to {x}, where they have long tables.", "{X} has plenty of room for a big party."),
  ("It is too noisy", "I wouldn't go to {x} for a quiet talk, because the music is terribly loud.", "At {x} you have to shout if you want to be heard."),
  ("You must book early", "{X} is so popular that you should reserve a table a week before.", "Don't just walk into {x}: without a reservation you won't get in."),
  ("It serves only vegetarian food", "There's no meat or fish on the menu at {x}.", "At {x} everything is made from vegetables, and you won't miss the meat."),
  ("It is surprisingly cheap", "I still can't believe how little I paid at {x}.", "{X} looks expensive, but the prices are lower than in most cafés."),
  ("It closes early", "Don't go to {x} after eight, because the kitchen stops working then.", "{X} is a place for lunch. In the evening you'll find the door locked.")]),
 ("Jobs for volunteers", "Let me tell you about the different teams that you can join.", "What is special about each team?",
  "the ticket team,the kitchen team,the garden team,the children's team,the press team,the music team,the night team", [
  ("It needs people who can drive", "For {x} you must have a driving licence.", "If you join {x}, you'll be asked to drive a small van."),
  ("It works in the early morning", "{X} starts at six, when the others are still asleep.", "You have to be an early bird for {x}: most of the work is done before breakfast."),
  ("It offers training", "Before you begin in {x}, we'll give you a two-day course.", "You don't need any experience for {x}, since you'll be taught everything."),
  ("It has the most members", "More people have signed up for {x} than for any other.", "{X} is by far the biggest, with more than thirty people."),
  ("It needs foreign languages", "In {x} you'll talk to guests from abroad, so you should speak at least two languages.", "We're looking for people with good French or Spanish for {x}."),
  ("It involves heavy lifting", "You need to be strong for {x}, because there are a lot of boxes to carry.", "If you have a bad back, please don't choose {x}."),
  ("It is led by a student", "The head of {x} is only nineteen and still at university.", "{X} is run by a second-year student, and she does it very well.")]),
 ("Rooms in the museum", "Here is what you should know about the single rooms.", "What does the guide say about each room?",
  "the Map Room,the Clock Room,the Glass Room,the Ship Room,the Costume Room,the Coin Room,the Egyptian Room", [
  ("Photographs are forbidden there", "Please put your cameras away before you enter {x}.", "You may take pictures everywhere except in {x}."),
  ("It was opened recently", "{X} is our newest room. We opened it only in March.", "Those of you who were here last year won't know {x}, which didn't exist then."),
  ("It is kept dark", "There's very little light in {x}, because the objects are sensitive.", "Your eyes will need a minute to get used to {x}, where the lamps are very weak."),
  ("Visitors may touch the objects", "In {x}, unlike the others, you can take things in your hands.", "Children love {x}, because they're allowed to touch everything."),
  ("Its contents belong to a private owner", "Nothing in {x} belongs to the museum. A local family has lent it to us.", "Everything in {x} is on loan from a collector who wants to remain unknown."),
  ("It contains the oldest object", "In {x} you'll find something that is older than anything else in the building.", "The most ancient piece that we own is in {x}."),
  ("It is going to be rebuilt", "From next month {x} will be closed for building work.", "Have a good look at {x}, because in the spring we'll change it completely.")]),
 # the five lists below are used only in mock tests
 ("Student societies", "Finally, a few facts about some of the societies that you can join.", "What does the speaker say about each society?",
  "the Film Society,the Debating Society,the Mountain Club,the Drama Society,the Chess Society,the Gardening Club,the Jazz Society", [
  ("It won a prize last year", "{X} came first in a national competition in spring.", "We're all proud of {x}, which brought home a silver cup last year."),
  ("It meets online", "You don't have to leave your room for {x}, since the meetings are held by video.", "The members of {x} see one another only on the screen."),
  ("It was founded this year", "{X} is only three months old.", "{X} didn't exist before this autumn, so everything is still new."),
  ("It charges a high fee", "{X} isn't cheap: you'll pay more than for all the others together.", "Before you join {x}, look at the price, which is rather high."),
  ("It organises trips abroad", "With {x} you'll travel to a different country every summer.", "Last year {x} took its members to Norway, and this year it'll be Portugal."),
  ("It is looking for a new president", "{X} needs somebody to lead it, because the last president has just left.", "If you like responsibility, {x} has nobody at the top at the moment."),
  ("It helps people in the town", "The members of {x} visit old people in the neighbourhood every week.", "{X} spends much of its time working for local charities.")]),
 ("Day trips from the city", "Let me finish with the trips that we offer.", "What does the speaker say about each trip?",
  "the castle trip,the island trip,the vineyard trip,the cave trip,the market trip,the railway trip,the whale trip", [
  ("It depends on the weather", "{X} takes place only if the sea is calm and the sky is clear.", "Whether we can run {x} is decided each morning, when we've seen the forecast."),
  ("The price includes lunch", "On {x} you'll get a hot meal without paying extra.", "You needn't bring sandwiches on {x}, because we'll feed you."),
  ("Children travel free", "For {x}, anyone under twelve doesn't need a ticket.", "Families like {x}, since only the parents have to pay."),
  ("It leaves very early", "You'll have to get up at five if you want to go on {x}.", "The bus for {x} departs long before breakfast."),
  ("It is new this season", "We've never offered {x} before.", "{X} is being tried out for the first time this summer."),
  ("It involves a lot of walking", "Bring good shoes for {x}, because you'll be on your feet for hours.", "On {x} you'll cover about twelve kilometres on foot."),
  ("It is offered once a week", "{X} runs only on Wednesdays.", "There's just one chance in seven days to go on {x}.")]),
 ("New buses and trains", "Now I'd like to describe the changes line by line.", "What will change on each line?",
  "the Red Line,the Airport Line,the Coast Line,the University Line,the Night Line,the Hill Line,the Market Line", [
  ("It will run more often", "On {x} you'll wait no longer than five minutes from now on.", "{X} gets additional buses, one every five minutes."),
  ("It will become cheaper", "A ticket for {x} will cost a third less.", "Good news for your purse: the fare on {x} is going down."),
  ("It will have a longer route", "{X} will no longer end at the hospital but go on to the new houses.", "Three stops will be added at the end of {x}."),
  ("It will use electric vehicles", "There will be no more diesel on {x}, only batteries.", "{X} will be much quieter, since its engines will be electric."),
  ("It will close for repairs", "From June to August nothing will move on {x}, because the road is being renewed.", "{X} has to stop for the summer so that the bridge can be repaired."),
  ("It will carry bicycles", "You'll be able to take your bike with you on {x}.", "{X} gets special spaces for cyclists and their bikes."),
  ("It will stop running at weekends", "On Saturdays and Sundays you'll need another way to travel, because {x} will work only from Monday to Friday.", "{X} has so few passengers at the weekend that it'll rest on those two days.")]),
 ("Stalls at the market", "Let me tell you what to look out for.", "What does the speaker say about each stall?",
  "the cheese stall,the honey stall,the bread stall,the fruit stall,the soap stall,the plant stall,the spice stall", [
  ("You can watch things being made", "At {x} they work in front of your eyes.", "Stop at {x}, where you can see how the goods are produced."),
  ("It is run by one family", "{X} has belonged to the same family for four generations.", "Grandmother, mother and daughter work together at {x}."),
  ("It sells out quickly", "Go to {x} first, because there's nothing left after ten.", "Those who come late find {x} empty."),
  ("It accepts only cash", "You can't use a card at {x}.", "Take some coins with you to {x}, since they don't accept anything else."),
  ("It offers free samples", "At {x} you may try before you buy.", "They'll give you a little taste at {x} without asking for money."),
  ("It comes only once a month", "{X} isn't here every week, only on the first Saturday.", "You have to be lucky to find {x}, which visits us twelve times a year."),
  ("It has moved to another place", "{X} isn't by the church any more. You'll find it near the bridge.", "If you can't see {x} where it used to be, go round the corner.")]),
 ("Sessions at the conference", "There have been some changes to the programme, so please take notes.", "What is said about each session?",
  "the history session,the medicine session,the robotics session,the climate session,the education session,the music session,the law session", [
  ("It has been moved to a larger room", "So many people want to attend {x} that we've found a bigger hall for it.", "{X} won't be in Room Two, which is too small, but in the main hall."),
  ("It will be recorded", "If you miss {x}, you can watch it later on our website.", "There'll be cameras in {x}, so that others can see it afterwards."),
  ("It has been cancelled", "Unfortunately {x} will not take place, because the speaker is ill.", "Please cross out {x}. We had to give it up."),
  ("It will include practical work", "In {x} you won't just listen: you'll try things out yourselves.", "Roll up your sleeves for {x}, where everybody has to work with their hands."),
  ("It will be shorter than planned", "{X} will last only forty minutes instead of ninety.", "We've had to cut {x} by half."),
  ("It will be held in two languages", "For {x} there'll be an interpreter.", "You can follow {x} in English or in Spanish."),
  ("It requires registration", "You can't just walk into {x}. Please put your name on the list first.", "Only those who've signed up in advance can attend {x}.")]),
]
def list_talk(R, theme):
    """Five or six items, each with one remark; the same remark is never used twice."""
    title, start, task, items, opts = theme; its = R.sample(items.split(","), 6); order = R.sample(range(7), 6); rows = []
    for x, o in zip(its, order): s = R.choice(opts[o][1:]).replace("{X}", UP(x)).replace("{x}", x); rows.append((UP(x), o, s))
    return title, [start] + [s for *_, s in rows], task, [o[0] for o in opts], rows
