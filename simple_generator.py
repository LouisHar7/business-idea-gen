# Պարզ բիզնես գաղափարների գեներատոր
# Աշխատում է առանց լրացուցիչ գրադարանների

# Տվյալների բազաներ
listeners = ["Երիտասարդություն", "Ֆրիլանսերներ", "Փոքր բիզնես", "Կորպորատիվ հաճախորդներ", "Թոշակառուներ"]
services = ["Բջջային հավելված", "Ֆինանսական ծառայություն", "Խորհրդատվական ծառայություն", "Վարկային առաջարկներ",
            "Ներդրումային գործիքներ"]
features = ["Անհատականացում", "Խաղայնացում", "Ավտոմատացում", "Բլոկչեյն թափանցիկության համար",
            "Արհեստական բանականության վրա հիմնված վերլուծություն"]
delivery = ["Առցանց հարթակ", "API ինտեգրում", "Բջջային հավելված", "CRM ինտեգրում", "Օֆլայն խորհրդատվություն"]


def get_dative(audience):
    """Թիրախ խմբի համար հոլով հոլի ձև ստանալու ֆունկցիա"""
    if audience == "Երիտասարդություն":
        return "երիտասարդության"
    else:
        return audience + "ի"


def generate_all_ideas():
    """Գեներացնել բոլոր հնարավոր կոմբինացիաները"""
    ideas = []
    counter = 1

    for audience in listeners:
        for service in services:
            for feature in features:
                for delivery_method in delivery:
                    idea_text = f"{get_dative(audience)} համար նախատեսված {service}, որը ներառում է {feature} և մատուցվում է {delivery_method}։"

                    ideas.append({
                        'number': counter,
                        'audience': audience,
                        'service': service,
                        'feature': feature,
                        'delivery': delivery_method,
                        'full_idea': idea_text
                    })
                    counter += 1

    return ideas


def save_to_csv(ideas, filename="all_ideas.csv"):
    """Պահպանել CSV ֆայլում առանց pandas-ի"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("#,Թիրախ,Ծառայություն,Գործառույթ,Մատակարարում,Գաղափար\n")
        for idea in ideas:
            line = f"{idea['number']},{idea['audience']},{idea['service']},{idea['feature']},{idea['delivery']},\"{idea['full_idea']}\"\n"
            f.write(line)


def display_sample(ideas, count=10):
    """Ցուցադրել օրինակ գաղափարներ"""
    print(f"\n🔍 Առաջին {count} գաղափարները:")
    print("-" * 80)
    for i in range(min(count, len(ideas))):
        print(f"{ideas[i]['number']:3d}. {ideas[i]['full_idea']}")


def print_two_for_each_group():
    """Տպել 2 գաղափար երիտասարդությունից և 2 ական մնացած խմբերից"""
    ideas = generate_all_ideas()
    # Պահում ենք հաշիվը
    printed_counts = {aud: 0 for aud in listeners}
    total_needed = len(listeners) * 2

    print("\n📋 2 գաղափար «Երիտասարդություն» խմբից և 2 ական մնացածից:")
    print("-" * 80)

    for idea in ideas:
        aud = idea['audience']
        # Ստուգել, թե արդյոք պետք է տպենք այս լսարանից
        if printed_counts[aud] < 2:
            printed_counts[aud] += 1
            print(f"{idea['number']:3d}. ({aud}) {idea['full_idea']}")
        if sum(printed_counts.values()) == total_needed:
            break


def main():
    """Հիմնական ֆունկցիա"""
    print("🚀 Բիզնես գաղափարների գեներատոր գործարկվում է...")

    all_ideas = generate_all_ideas()
    print(f"✅ Գեներացվել է {len(all_ideas)} գաղափար")

    # Ցուցադրել օրինակ գաղափարներ
    display_sample(all_ideas, 10)

    # Պահպանել CSV ֆայլում
    save_to_csv(all_ideas)
    print(f"\n📁 Բոլոր գաղափարները պահպանվել են 'all_ideas.csv' ֆայլում")

    # Տպել հատուկ ցանկը
    print_two_for_each_group()

    # Վիճակագրություն
    print(f"\n📊 Վիճակագրություն:")
    print(f"   • Թիրախ խմբեր: {len(listeners)}")
    print(f"   • Ծառայություններ: {len(services)}")
    print(f"   • Գործառույթներ: {len(features)}")
    print(f"   • Մատակարարման ձևեր: {len(delivery)}")
    print(
        f"   • Ընդամենը կոմբինացիաներ: {len(listeners)} × {len(services)} × {len(features)} × {len(delivery)} = {len(all_ideas)}")


if __name__ == "__main__":
    main()
