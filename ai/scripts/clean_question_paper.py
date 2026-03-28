import os

# =========================
# OUTPUT PATH
# =========================
output_file = "ai/data/processed/question_papers/QP1/text/clean_qp.txt"


# =========================
# FULL QUESTIONS (FINAL CORRECT SET)
# =========================

def get_all_questions():

    return {

        # =========================
        # PART A
        # =========================
        "1a": "Provide any two examples of a personal assistant using speech recognition",

        "1b": "Explain the linguistic process that changes the singular noun mouse to its plural form mice and what this process is called",

        "1c": "How lemma plays a vital role in linguistics definitions",

        "1d": "Given a word International find its stem and affix using morphology",

        "1e": "What do you mean by syntax and semantic in NLP",

        "1f": "What are the two main approaches to syntax analysis used in treebanks",

        "1g": "What is the name of the parsing algorithm that uses a stack and buffer to process input symbols",

        "1h": "What does the CYK algorithm achieve in chart parsing",

        "1i": "Find the Jaccard distance between GOOD and GOAT for ngrams 2",

        "1j": "What are different operations in Edit Distance Method",


        # =========================
        # PART B
        # =========================
        "2": "Determine the performance of approaches in structure of documents",

        "3": "Illustrate about unification based morphology with example",

        "4": "Illustrate about topic boundary detection method",

        "5": """Construct the Shift Reduce parsing for the following grammar:
S -> a + a
S -> a - a | a
S -> (a)
For the string a-(a+a)""",

        "6": """Given a CFG G = (V, T, P, S) where productions are:
S -> SA
A -> AA
S -> a
A -> b
String: abbb
Show that the above string is a member of the given grammar or not using CYK algorithm""",

        "7": """Evaluate the following distances for the given two strings: algorithm and logarithm
a) Jaccard Distance (ngrams = 3)
b) Edit Distance Method (with list of operations to be specified)"""
    }


# =========================
# SAVE FUNCTION
# =========================

def save_questions(questions):

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Sort properly: 1a,1b,...2,3...
    sorted_keys = sorted(questions.keys(), key=lambda x: (int(x[0]), x))

    with open(output_file, "w", encoding="utf-8") as f:
        for key in sorted_keys:
            f.write(f"{key} | {questions[key]}\n")

    print("\n✅ ALL QUESTIONS SAVED SUCCESSFULLY")
    print("📁 File:", output_file)


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    questions = get_all_questions()

    save_questions(questions)