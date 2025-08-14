import random

def get_inputs(prompts):
    answers=[]
    for p in prompts:
        a = input(f"Enter {p}:")
        answers.append(a)
    return answers

def make_story(template,placeholders,answers):
    try:
        story = template.format(*answers)
    except Exception as e :
        story = "Error building story:"+str(e)
    return story

def choose_template(templates):
    print("\nChoose a story template:")
    for i,(name,tpl,prompts) in enumerate (templates):
        print(f" {i+1}. {name}")
    choice = input("Enter number(or press Enter for random):").strip()
    if choice.isdigit():
        idx = int(choice) - 1
        if 0<= idx<len(templates):
            return templates[idx]
    return random.choice(templates)

def main():
    templates =[
        (
            "A Day ath the Zoo",
            "Today I went to the zoo. I saw a(n) {0} {1} jumping up and down in its true"
            "He {2} {3} through the large tunnel.I was so {4}!",
            ["an adjective","a noun","a verb(past)","an adverb","an emotion"]

        ),
        (
            "The Silly Scientist",
            "Dr. {0} invented a machine that turns {1} into {2}."
            "When it activated,it made a loud {3} sound and smelled like {4}",
            ["a name","a plural noun","another noun","a sound","a smell"]
        ),
        (
            "Space Adventure",
            "On my spaceship called {0},I visited planet {1}.The aliens there had {2} eyes"
            "and ate only {3}.I felt {4} but waved anyway.",
            ["a ship name","a planet name","a number","a food(plural)","an emotion"]
        )
    ]

    print("Welcome to Mad Libs!")
    while True:
        name,template,prompts = choose_template(templates)
        print(f"\nSelected: {name}\n")
        answers = get_inputs(prompts)
        story = make_story(template,prompts,answers)
        print("\n---Your Mad Lib---")
        print(story)
        print("------------------\n")
        
        again = input("Do you want to play again?(yes/no):").strip().lower()
        if again !="yes":
            print ("Thanks for playing Mad Libs! Goodbye.")
            break
if __name__ == "__main__":
    main()

