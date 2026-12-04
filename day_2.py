input_str = "ryyrvrbobvovorobrvvobbororboyvvrbobroboborovboryroyorrooorbborboboyooovrrorovrvbrrryooooorrbrorrrybyrrvyrbborooroooryboyvvybybrbrovyrrrobbrbyybrrvrrryovrovyyvyrrborobrvrobryyrborvovrrrroorrrvryryrryyovbvyboybvoorrbybbrvrbvooyoybborbybvboooorvoyrybrbbrrbbryobrrbrrbrrrooyrrrovvrbrrrbrobrobboyrrrbrororbvrrybvoyovyvbbbrooyvbrrooboobrbrbrborrrryrvborboororryvbrrbrrrbbyobbrryoovbbbyoobbryboobrrrborbbrorvyybvborvoorobrbyrrvbyorybbvbyobboryoorrbvorvbbbyvoryorybrbroobrorryyyroorbovbybrrbrrobbbbvorovryrovbrrrrybrorbryboorvboyrvoorrrbrbvovbbvrvrororobbbrrvroooyobvooyvrbrroyrrroryvrbboyrrvorooorybbyvorrorobbrorbborrbbbbvovryvbvbvvooybbboyyrbrvyvrroobobroyoorroyroovoobborrobyroobrboroooovoobbbvrorrrovrbrybbvbyobyrbbybrbyoroyobbbrvrvyrrobyoobrorvyoroborrorroryoyboyvooobbobyvvbyrbrrbbbrroroyrorbvororrooybobroobrrbbrrorbrboobrbobbrboyvvboooryrorvrvrbrbovrrrrbvrorrooroobyoobbyboryrvryrbbrorybyoooorbrrbobbyooryborybvbybrovobroyyovvvrvoyrovryvroybrvvyroyboooybooyorrorbrobobvoyoobyryyryvoobovbyybovybovoryrorrvrorrybyybrrboo"


def t1(input_str):
    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    distance: int = 0

    previous: str = "r"

    for c in input_str:
        if c not in waypoints:
            continue

        if c == previous:
            distance += 6

        else:
            d = waypoints[c] - waypoints[previous]

            if d < 0:
                d += 6

            distance += d
            previous = c

    return distance

# haluttu muoto luultavasti rrrvvvbbbgggyyyooo, koska aina ekaksi 6 ja sitten 5 ja, jos ei ole niin seuraavaksi tulee aina toisiksi isoimmat noiden jälkeen


def rearrange_input(input_str) -> str:
    order = "rvbgyo"

    result = ""

    for c in order:
        instances: int = input_str.count(c)

        result += instances * c

    return result


def t2(input_str):
    rearranged_input = rearrange_input(input_str)

    return t1(rearranged_input)


# print(t1(input_str))

print(t2(input_str))
