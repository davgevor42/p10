
def spell_combiner(spell1, spell2):
    def combined_spell(*args, **kwargs):
        res1 = spell1(*args, **kwargs)
        res2 = spell2(*args, **kwargs)
        return (res1, res2)
    return combined_spell

def power_amplifier(base_spell, multiplier):
    def amplified_spell(*args, **kwargs):
        return (base_spell(*args, **kwargs)) * multiplier
    return amplified_spell

def conditional_caster(condition, spell):
    def cast_with_condition(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        else:
            return "Spell fizzled"
    return cast_with_condition

def spell_sequence(spells):
    def cast_all(*args, **kwargs):
        results = []
        for spell in spells:
            outcome = spell(*args, **kwargs)
            results.append(outcome)
        return results

    return cast_all

def spell1(target="Dragon"):
    return f"Fireball hits {target}"

def spell2(target="Dragon"):
    return f"Heals {target}"

def fireball():
    return 10

def check_cond(a):
    return a > 10

def Dragon(a):
    return "ok"



if __name__ == "__main__":
    # print("\nTesting spell combiner...")
    # combined = spell_combiner(spell1, spell2)
    # final_outcome = combined()
    
    # print(f"Combined spell result: {final_outcome[0]}, {final_outcome[1]}")
    # m_f = power_amplifier(fireball, 3)
    # print(m_f())

    # c_c = conditional_caster(check_cond, Dragon)
    # print(c_c(8))

    # spell_list = [spell1, spell2, fireball]
    # combo_move = spell_sequence(spell_list)
    # print(combo_move())

