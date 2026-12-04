import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def average(values):
    total = 0
    for value in values:
        total += value

    return total / len(values)


def train_ai(path="voitures.csv"):
    # reading the file
    cars = pd.read_csv(path)

    # getting the data
    X = cars[VARIABLES]
    y = cars[TARGET]

    # spliting the data (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # training the model
    modele3 = LinearRegression()
    modele3.fit(X_train, y_train)

    # returning the trained model and the data to test it
    return (modele3, cars.loc[X_test.index])


def read_propositions(text):
    # handling the french comma
    text = text.replace(",", ".")

    # try converting text to float
    try:
        number = float(text)

    # returning None if convertion fails (ex: text is not numeric)
    except ValueError:
        return None

    # returning None if the entered value is negative
    if number <= 0:
        return None

    return number


def compare(proposition_player, proposition_ai, real_value):
    # calculate errors
    error_player = abs(real_value - proposition_player)
    error_ai = abs(real_value - proposition_ai)

    if error_player > error_ai:
        return "ai"
    elif error_player < error_ai:
        return "player"
    else:
        return "draw"


def play_game(modele, test, nb_rounds=5):
    # pick random cars from the test dataset
    cars = test.sample(nb_rounds)

    # prepare scores and error lists for average
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    for _, car in cars.iterrows():
        # display the car stats
        print(
            f"{car['name']} ({car['year']}) - {car['weight']} kg, {car['horsepower']} ch, {car['cylinders']} cm3"
        )

        # getting both propositions
        proposition_player = None
        while proposition_player == None:
            proposition_player = read_propositions(
                input("Votre estimation (L/100km) : ")
            )

        proposition_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]

        # comparing both propositions to the actual target
        winner = compare(proposition_player, proposition_ai, car["conso_l100km"])

        # updating scores
        if winner == "player":
            score_player += 1
        elif winner == "ai":
            score_ai += 1

        # displaying results
        print(
            f"  Vraie conso : {car['conso_l100km']} | Vous : {proposition_player} | IA : {proposition_ai} -> gagnant : {winner}"
        )
        print(f"Score : vous {score_player} - {score_ai} IA")

        # updating error lists
        errors_player.append(abs(car["conso_l100km"] - proposition_player))
        errors_ai.append(abs(car["conso_l100km"] - proposition_ai))

    # game over
    print("Partie terminée !")

    # displaying average error
    print(f"Votre erreur moyenne : {average(errors_player)} L/100 km")
    print(f"Erreur moyenne de l'IA : {average(errors_ai)} L/100 km")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
