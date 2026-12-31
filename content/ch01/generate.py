"""Chapter 1, Set Language, written in our own words. Run: python3 content/ch01/generate.py
Every worked example is computed and asserted here before the lesson files are written."""
import json, pathlib
from itertools import combinations

def T(text): return {'type': 'text', 'text': text}
def E(latex, alt): return {'type': 'equation', 'latex': latex, 'alt': alt}
def V(alt, sets=2, shade=(), values=None, names=None):
    b = {'type': 'venn', 'sets': sets, 'shade': list(shade), 'alt': alt}
    if values: b['values'] = values
    if names: b['names'] = names
    return b
# A phrase is (spoken Tamil, English on screen[, pause])
def C(title, blocks, *phrases, because=()): return (title, blocks, phrases, because)

S = set
def subsets(s): return [set(c) for n in range(len(s) + 1) for c in combinations(sorted(s), n)]

LESSONS = []
def lesson(i, title, *cards, variant_of=None): LESSONS.append((i, title, cards, variant_of))

# ---- checks for the examples used below ----
assert set('BANANA') == set('BAN')
assert {x for x in range(1, 20) if x % 2 == 0 and x < 10} == {2, 4, 6, 8}
assert len(subsets({1, 2, 3})) == 8
U, A, B = S(range(1, 9)), {1, 2, 3, 4}, {3, 4, 5}
assert U - A == {5, 6, 7, 8} and A | B == {1, 2, 3, 4, 5} and A & B == {3, 4}
assert A - B == {1, 2} and B - A == {5} and A ^ B == {1, 2, 5}
P, Q, R = {1, 2}, {2, 3}, {3, 4}
assert (P | Q) | R == P | (Q | R) == {1, 2, 3, 4} and (P & Q) & R == P & (Q & R) == set()
assert {1, 2} - {2, 3} != {2, 3} - {1, 2}
X, Y, Z = {1, 2, 3}, {3, 4}, {3, 5}
assert X | (Y & Z) == (X | Y) & (X | Z) == {1, 2, 3}
assert X & (Y | Z) == (X & Y) | (X & Z) == {3}
assert U - (A | B) == (U - A) & (U - B) == {6, 7, 8}
assert U - (A & B) == (U - A) | (U - B) == {1, 2, 5, 6, 7, 8}
M, N, O = {1, 2, 3, 4}, {2, 5}, {3, 6}
assert M - (N | O) == (M - N) & (M - O) == {1, 4}
assert M - (N & O) == (M - N) | (M - O) == M
assert 30 + 25 - 10 == 45 and 30 - 10 == 20 and 25 - 10 == 15
assert 20 + 15 + 10 - 8 - 5 - 4 + 2 == 30
# three-set regions for the last example: only a, only b, only c, two only, all three
parts = {'a': 9, 'b': 5, 'c': 3, 'ab': 6, 'ac': 3, 'bc': 2, 'abc': 2}
assert sum(v for k, v in parts.items() if 'a' in k) == 20 and sum(v for k, v in parts.items() if 'b' in k) == 15
assert sum(v for k, v in parts.items() if 'c' in k) == 10 and sum(parts.values()) == 30

# 1.1 to 1.3, scripts approved by Prabu on 2026-12-30: one class and its matches
cricket = {'Anu', 'Bala', 'Chitra', 'Esha'}
football = {'Bala', 'Chitra', 'Deepa'}
hockey = {'Chitra', 'Deepa', 'Esha', 'Farid', 'Gita'}
assert cricket & football & hockey == {'Chitra'} and 'Farid' not in cricket
pair = {'Anu', 'Bala'}
assert len(subsets(pair)) == 4 == 2 ** 2 and len([s for s in subsets(pair) if s != pair]) == 3 and 2 ** 3 == 8
assert {'Anu', 'Esha'} <= cricket and {'Farid', 'Gita'} <= hockey and not {'Anu', 'Esha'} & {'Farid', 'Gita'}
assert cricket & football == {'Bala', 'Chitra'} and set('BANANA') == set('BAN') and len('BANANA') == 6
def TB(head, *rows): return {'type': 'table', 'head': head, 'rows': [list(r) for r in rows]}
NAMES4 = 'Anu, Bala\nChitra, Esha'

lesson('ch01-01-sets', '1.1 What is a set?',
  C('Which list can we trust?', [TB(['List', 'Do we all agree?'], ['Who played cricket?', 'Yes: a set'], ['Who plays well?', 'No: not a set'])],
    ('நம்ம class-ஓட sports teacher-க்கு சில list வேணும்.', 'Our sports teacher wants some lists.'),
    ('Cricket யார் விளையாடினாங்க? எல்லாரும் அதே நாலு பேரைத் தான் சொல்லுவாங்க.', 'Who played cricket? Everyone names the same four.'),
    ('யார் நல்லா விளையாடுறாங்க? ஒவ்வொருத்தரும் வேற வேற பேர் சொல்லுவாங்க.', 'Who plays well? Everyone says something different.'),
    ('ஒரு collection-ல என்ன இருக்குன்னு எல்லாரும் ஒத்துக்கிட்டா, அது well-defined. அது தான் set.', 'When we all agree what is inside, it is well-defined, and that is a set.')),
  C('Elements', [E(r'\begin{array}{c} A = \{\text{Anu, Bala, Chitra, Esha}\} \\ \text{Anu} \in A \\ \text{Farid} \notin A \end{array}', 'A is Anu, Bala, Chitra, Esha. Anu belongs to A. Farid does not belong to A.')],
    ('A அப்படிங்கிற set-ல cricket விளையாடின நாலு பேர்: Anu, Bala, Chitra, Esha.', 'Set A holds the four cricket players: Anu, Bala, Chitra, Esha.'),
    ('Set-க்குள்ள இருக்கிற ஒவ்வொருத்தரையும் element-ன்னு சொல்லுவோம்.', 'Each one inside is called an element.'),
    ('Anu உள்ள இருக்காங்க. அதனால Anu belongs to A.', 'Anu is inside, so Anu belongs to A.'),
    ('Farid cricket விளையாடல. அதனால Farid does not belong to A.', 'Farid did not play cricket, so Farid does not belong to A.')),
  C('Three ways to write it', [TB(['Way', 'Set A'], ['Words', 'Students who played cricket'], ['Rule', '{x : x played cricket}'], ['List', '{Anu, Bala, Chitra, Esha}'])],
    ('ஒரே set-ஐ மூணு விதமா எழுதலாம்.', 'The same set can be written in three ways.'),
    ('வார்த்தைகள்ல: cricket விளையாடின students. இது descriptive form.', 'In words: the students who played cricket. This is descriptive form.'),
    ('Rule-ஆ: set of x, such that x cricket விளையாடினவங்க. இது set builder form.', 'As a rule: all x such that x played cricket. This is set builder form.'),
    ('பேர்களை list பண்ணினா: Anu, Bala, Chitra, Esha. இது roster form. மூணும் ஒரே set தான்.', 'List the names: roster form. All three are the same set.')),
  C('Once is enough', [E(r'\{\text{Anu, Bala}\} = \{\text{Bala, Anu}\}', 'The set Anu, Bala equals the set Bala, Anu.'), E(r'\text{BANANA} \rightarrow \{B, A, N\}', 'The letters of BANANA give the set B, A, N.')],
    ('Set ஒரே ஒரு கேள்விக்கு தான் பதில் சொல்லும்: உள்ள இருக்கா, இல்லையா?', 'A set answers only one question: is it inside?'),
    ('அதனால ஒரு பேரை ஒரு தடவை தான் எழுதணும். Order மாறினாலும் அதே set. Anu, Bala-வும், Bala, Anu-வும் ஒண்ணு தான்.', 'So we write a name once, and order does not matter.'),
    ('BANANA-ல ஆறு letters. ஆனா வித்தியாசமானது மூணு தான்: B, A, N.', 'BANANA has six letters but only three different ones: B, A, N.')))

lesson('ch01-02-types', '1.2 Types of sets',
  C('Empty and singleton', [E(r'\text{Played chess} = \{\ \}', 'The set of students who played chess is empty.'), E(r'\text{Played all three} = \{\text{Chitra}\}', 'The set of students who played all three is Chitra.')],
    ('நம்ம class-ல chess யாருமே விளையாடல. அந்த set-ல ஒண்ணுமே இல்ல.', 'Nobody in our class played chess, so that set has nothing inside.'),
    ('காலியா இருக்கிற பெட்டி மாதிரி. அதனால அது empty set.', 'Like an empty box: it is the empty set.'),
    ('Cricket, football, hockey மூணும் விளையாடினது Chitra மட்டும்.', 'Only Chitra played cricket, football and hockey.'),
    ('Single அப்படின்னா ஒண்ணே ஒண்ணு. ஒரு element மட்டும் இருக்கிற set, singleton set.', 'Single means just one. A set with one element is a singleton set.')),
  C('Finite and infinite', [TB(['Set', 'Can we finish counting?'], ['Students in our class', 'Yes: finite'], ['{1, 2, 3, ...}', 'No: infinite'])],
    ('நம்ம class-ல எத்தனை பேர்னு எண்ணி முடிக்கலாம். அதுக்கு ஒரு முடிவு இருக்கு. அது finite set.', 'We can finish counting our class. It has an end: a finite set.'),
    ('ஒண்ணு, ரெண்டு, மூணுன்னு numbers எண்ணிக்கிட்டே போனா, முடியவே முடியாது. அது infinite set.', 'Counting numbers never end: an infinite set.')),
  C('How many', [E(r'A = \{\text{Anu, Bala, Chitra, Esha}\}', 'A is Anu, Bala, Chitra, Esha.'), E(r'n(A) = 4', 'n of A equals 4.')],
    ('Cardinal number அப்படின்னா, set-ல எத்தனை elements இருக்கு, அவ்வளவு தான்.', 'Cardinal number just means how many elements.'),
    ('Cricket set A-ல Anu, Bala, Chitra, Esha, நாலு பேர். அதனால n of A, equal to, நாலு.', 'Cricket set A has four students, so n of A equals 4.')),
  C('Equal or equivalent?', [E(r'\{\text{Anu, Bala}\} = \{\text{Bala, Anu}\}', 'The set Anu, Bala equals the set Bala, Anu.'), E(r'\{\text{Anu, Bala}\} \approx \{\text{Farid, Gita}\}', 'The set Anu, Bala is equivalent to the set Farid, Gita.')],
    ('ரெண்டு set-லயும் அதே students இருந்தா, equal sets. Anu, Bala-வும், Bala, Anu-வும் equal.', 'The same students make equal sets.'),
    ('Students வேற, ஆனா எண்ணிக்கை மட்டும் ஒண்ணுன்னா, equivalent sets.', 'Different students but the same count: equivalent sets.'),
    ('Anu, Bala-வும், Farid, Gita-வும்: ரெண்டு, ரெண்டு. அதனால equivalent.', 'Two and two, so they are equivalent.')))

lesson('ch01-03-subsets', '1.3 Subsets and power sets',
  C('Universal set and subset', [T('U = our class'), E(r'A \subseteq U', 'A is a subset of U.'), V('The cricket players, a circle inside our class', sets=1, names={'a': 'Cricket'}, values={'a': NAMES4})],
    ('நாம பேசுற எல்லாரும் சேர்ந்தது universal set. இங்க அது நம்ம class. அதை U-ன்னு எழுதுவோம்.', 'Everyone we are talking about is the universal set, U. Here it is our class.'),
    ('Sub அப்படின்னா, உள்ள இருக்கிற ஒரு பகுதி.', 'Sub means a part inside.'),
    ('Cricket விளையாடினவங்க எல்லாரும் நம்ம class தான். அதனால A is a subset of U.', 'All the cricket players are from our class, so A is a subset of U.')),
  C('Who goes on stage?', [TB(['Teacher calls', 'Subset'], ['Anu only', '{Anu}'], ['Bala only', '{Bala}'], ['Both', '{Anu, Bala}'], ['Nobody', '{ }'])],
    ('Anu, Bala ரெண்டு பேர்ல, teacher யாரை வேணாலும் stage-க்கு கூப்பிடலாம்.', 'From Anu and Bala, the teacher may call anyone to the stage.'),
    ('Anu மட்டும், Bala மட்டும், ரெண்டு பேரும், இல்ல யாருமே இல்ல. நாலு subsets.', 'Anu, Bala, both, or nobody: four subsets.'),
    ('ரெண்டு பேரையும் கூப்பிட்டாலும், எல்லாரும் அந்த ரெண்டு பேர்ல இருந்து தான். அதனால ஒவ்வொரு set-ம் தனக்கே subset.', 'Calling both is allowed: everyone called is from the pair. So a set is a subset of itself.'),
    ('யாரையுமே கூப்பிடலன்னா, வெளில இருந்து ஒருத்தர் கூட வரல. அதனால empty set-ம் subset.', 'Calling nobody is allowed: not one person is from outside. So the empty set is a subset.')),
  C('Proper subset', [TB(['Subset', 'Proper?'], ['{Anu}', 'Yes'], ['{Bala}', 'Yes'], ['{ }', 'Yes'], ['{Anu, Bala}', 'No'])],
    ('Proper subset அப்படின்னா, ஒருத்தரையாவது விட்டுட்டுப் போகணும்.', 'A proper subset leaves at least one out.'),
    ('Table-ஐ பாருங்க: Anu மட்டும், Bala மட்டும், யாருமே இல்ல. இந்த மூணும் proper.', 'Anu only, Bala only and nobody are proper.'),
    ('ரெண்டு பேரும் இருக்கிறது proper இல்ல. ஏன்னா யாரையும் விடல.', 'Both is not proper: nobody is left out.')),
  C('Power set', [
      E(r'\begin{array}{c} P(A) = \{\,\{\ \},\ \{\text{Anu}\}, \\ \{\text{Bala}\},\ \{\text{Anu, Bala}\}\,\} \end{array}', 'P of A has the empty set, Anu, Bala, and Anu with Bala.'),
      E(r'\begin{array}{c} n[P(A)] = 2^{m} \\ = 2^{2} = 4 \end{array}', 'The number of subsets is 2 to the power m, which is 2 squared, 4.'),
      E(r'\begin{array}{c} \text{proper} = 2^{m} - 1 \\ = 4 - 1 = 3 \end{array}', 'Proper subsets are 2 to the power m minus 1, which is 3.')],
    ('எல்லா subsets-ஐயும் ஒரு set-ஆ சேர்த்தா, அது power set, P of A.', 'All the subsets together make the power set, P of A.'),
    ('ஒவ்வொருத்தருக்கும் ரெண்டு choice: கூப்பிடலாம், இல்ல விடலாம்.', 'Each student has two choices: called or not.'),
    ('Formula: two to the power m. m அப்படின்னா எத்தனை பேர். ரெண்டு பேருக்கு, two into two, நாலு. மூணு பேருக்கு எட்டு.', 'The formula is 2 to the power m. Two students give 4; three give 8.'),
    ('Proper subsets-க்கு, அந்த முழு set-ஐ விட்டுடுங்க: two to the power m, minus one. இங்க, நாலு minus ஒண்ணு, மூணு.', 'For proper subsets leave out the full set: 4 minus 1 is 3.')),
  C('Overlapping or disjoint?', [
      V('Cricket and football share Bala and Chitra', shade=['ab'], names={'a': 'Cricket', 'b': 'Football'}, values={'a': 'Anu\nEsha', 'ab': 'Bala\nChitra', 'b': 'Deepa'}),
      {**V('Two separate circles: Anu and Esha, and Farid and Gita', names={'a': 'Group 1', 'b': 'Group 2'}, values={'a': 'Anu\nEsha', 'b': 'Farid\nGita'}), 'apart': True}],
    ('மேல இருக்கிற diagram-ல shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. Cricket, football ரெண்டுலயும் Bala, Chitra. இது overlapping sets.', 'Top diagram: the shaded part. Bala and Chitra are in both, so these sets overlap.'),
    ('கீழ ரெண்டு circle-ம் தனித்தனியா இருக்கு. Anu, Esha ஒரு பக்கம், Farid, Gita இன்னொரு பக்கம். Common-ஆ யாரும் இல்ல.', 'Below, the circles stand apart: nobody is in both groups.'),
    ('அது disjoint sets: சேராம தனியா இருக்கிறது.', 'These are disjoint sets: not joined.')))

EX = r'\begin{gathered} U = \{1, \ldots, 8\} \\ A = \{1, 2, 3, 4\},\ B = \{3, 4, 5\} \end{gathered}'
EXA = 'U is 1 to 8. A is 1, 2, 3, 4. B is 3, 4, 5.'
lesson('ch01-04-operations', '1.4 Complement, union, intersection',
  C('Our example', [E(EX, EXA), V('1 and 2 only in A, 3 and 4 in both, 5 only in B, 6 7 8 outside', values={'a': '1, 2', 'ab': '3, 4', 'b': '5', 'u': '6, 7, 8'})],
    ('Sets-ஐ படமா வரைஞ்சா, அது Venn diagram.', 'A Venn diagram draws sets as pictures.', 'long'),
    ('இந்த example-ஐ வெச்சு set operations பார்க்கலாம்.', 'We will use this example for the set operations.', 'long')),
  C('Complement', [E(r"A' = \{5, 6, 7, 8\}", 'A complement is 5, 6, 7, 8.'), V('Everything outside A is shaded', shade=['b', 'u'])],
    ('U-ல இருக்கு, ஆனா A-ல இல்ல. அந்த elements எல்லாம் A complement.', 'Elements of U that are not in A form the complement of A.', 'long'),
    ('இங்க A complement, five, six, seven, eight.', "Here A' is 5, 6, 7, 8.", 'long')),
  C('Union', [E(r'A \cup B = \{1, 2, 3, 4, 5\}', 'A union B is 1, 2, 3, 4, 5.'), V('Both circles are fully shaded', shade=['a', 'ab', 'b'])],
    ('A-ல, அல்லது B-ல, அல்லது ரெண்டுலயும் இருக்கிற எல்லா elements-ம் A union B.', 'Everything in A, or in B, or in both, is A union B.', 'long'),
    ('Three-யும் four-உம் ரெண்டுலயும் இருக்கு. ஆனா ஒரு தடவை தான் எழுதணும்.', '3 and 4 are in both, but are written once.', 'long')),
  C('Intersection', [E(r'A \cap B = \{3, 4\}', 'A intersection B is 3, 4.'), V('Only the overlap is shaded', shade=['ab'])],
    ('ரெண்டு set-லயும் common-ஆ இருக்கிற elements தான் A intersection B.', 'The common elements form A intersection B.', 'long'),
    ('Union-க்கு, அல்லது. Intersection-க்கு, ரெண்டுலயும்.', 'Union means "or". Intersection means "in both".', 'long')))

lesson('ch01-05-difference', '1.5 Difference and symmetric difference',
  C('A minus B', [E(EX, EXA), E(r'A - B = \{1, 2\}', 'A minus B is 1, 2.'), V('The part of A outside B is shaded', shade=['a'])],
    ('A-ல இருக்கு, ஆனா B-ல இல்ல. அது A difference B.', 'In A but not in B: this is A minus B.', 'long'),
    ('இங்க one, two.', 'Here it is 1 and 2.', 'long')),
  C('B minus A', [E(r'B - A = \{5\}', 'B minus A is 5.'), V('The part of B outside A is shaded', shade=['b'])],
    ('B-ல இருக்கு, ஆனா A-ல இல்ல. அது B difference A. இங்க five.', 'In B but not in A: B minus A, which is 5.', 'long'),
    ('A difference B-யும் B difference A-யும் ஒண்ணு இல்ல.', 'A minus B and B minus A are not the same.', 'long')),
  C('Symmetric difference', [E(r'\begin{gathered} A \,\triangle\, B = (A - B) \cup (B - A) \\ = \{1, 2, 5\} \end{gathered}', 'A symmetric difference B is A minus B union B minus A, which is 1, 2, 5.'), V('Both circles shaded except the overlap', shade=['a', 'b'])],
    ('A difference B-யும், B difference A-யும் சேர்த்தா, symmetric difference.', 'Joining both differences gives the symmetric difference.', 'long'),
    ('அதாவது, union-ல இருந்து common elements-ஐ எடுத்துட்டா கிடைக்கிறது.', 'It is the union with the common elements removed.', 'long')))

lesson('ch01-06-commutative', '1.6 Commutative and associative',
  C('Commutative', [E(r'\begin{gathered} A \cup B = B \cup A \\ A \cap B = B \cap A \end{gathered}', 'A union B equals B union A. A intersection B equals B intersection A.')],
    ('Set-களோட order-ஐ மாத்தினாலும் answer மாறலன்னா, அது commutative property.', 'If swapping the sets gives the same answer, the operation is commutative.', 'long'),
    ('Union-உம் intersection-உம் commutative.', 'Union and intersection are both commutative.', 'long')),
  C('Difference is not', [E(r'\begin{gathered} \{1, 2\} - \{2, 3\} = \{1\} \\ \{2, 3\} - \{1, 2\} = \{3\} \end{gathered}', '1, 2 minus 2, 3 is 1. 2, 3 minus 1, 2 is 3.')],
    ('ஆனா difference commutative இல்ல.', 'But difference is not commutative.', 'short'),
    ('Order மாத்தினா, one கிடைச்ச இடத்துல three கிடைக்குது.', 'Swapping the order gives 3 instead of 1.', 'long')),
  C('Associative: union', [E(r'\begin{gathered} P = \{1, 2\},\ Q = \{2, 3\},\ R = \{3, 4\} \\ (P \cup Q) \cup R = P \cup (Q \cup R) \\ = \{1, 2, 3, 4\} \end{gathered}', 'P is 1, 2. Q is 2, 3. R is 3, 4. Either grouping of the union gives 1, 2, 3, 4.')],
    ('மூணு sets இருக்கும்போது, எந்த ரெண்டை முதல்ல சேர்த்தாலும் answer ஒண்ணு தான்.', 'With three sets, it does not matter which pair we join first.', 'long'),
    ('இது தான் associative property.', 'This is the associative property.', 'long')),
  C('Associative: intersection', [E(r'(P \cap Q) \cap R = P \cap (Q \cap R) = \varnothing', 'Either grouping of the intersection gives the empty set.')],
    ('Intersection-க்கும் இதே property உண்டு.', 'Intersection is associative too.', 'long'),
    ('இந்த மூணு set-க்கும் common element இல்ல. அதனால empty set.', 'These three share no element, so we get the empty set.', 'long')))

lesson('ch01-07-distributive', '1.7 Distributive property',
  C('Union over intersection', [E(r'\begin{gathered} A \cup (B \cap C) \\ = (A \cup B) \cap (A \cup C) \end{gathered}', 'A union, B intersection C, equals A union B, intersection, A union C.'), V('A together with the overlap of B and C', sets=3, shade=['a', 'ab', 'ac', 'abc', 'bc'])],
    ('Union-ஐ bracket-க்குள்ள இருக்கிற ரெண்டு set-க்கும் பிரிச்சு குடுக்கலாம்.', 'Union can be shared out over both sets in the bracket.', 'long'),
    ('A union, B intersection C அப்படிங்கிறது, A union B, intersection, A union C.', 'A union (B intersection C) equals (A union B) intersection (A union C).', 'long')),
  C('Check with numbers', [E(r'\begin{gathered} A = \{1, 2, 3\},\ B = \{3, 4\},\ C = \{3, 5\} \\ A \cup (B \cap C) = \{1, 2, 3\} \\ (A \cup B) \cap (A \cup C) = \{1, 2, 3\} \end{gathered}', 'With A 1, 2, 3, B 3, 4 and C 3, 5, both sides are 1, 2, 3.')],
    ('B intersection C-ல three மட்டும் தான். அதை A-ஓட சேர்த்தா, one, two, three.', 'B intersection C is just 3. Joined with A: 1, 2, 3.', 'long'),
    ('இன்னொரு பக்கமும் அதே answer வருது.', 'The other side gives the same answer.', 'long')),
  C('Intersection over union', [E(r'\begin{gathered} A \cap (B \cup C) \\ = (A \cap B) \cup (A \cap C) = \{3\} \end{gathered}', 'A intersection, B union C, equals A intersection B, union, A intersection C, which is 3.'), V('The parts of A that are also in B or C', sets=3, shade=['ab', 'ac', 'abc'])],
    ('Intersection-ஐயும் அதே மாதிரி பிரிச்சு குடுக்கலாம்.', 'Intersection can be shared out the same way.', 'long'),
    ('நம்ம example-ல ரெண்டு பக்கமும் three தான் வருது.', 'In our example both sides are 3.', 'long')))

lesson('ch01-08-demorgan', "1.8 De Morgan's laws",
  C('Complement of a union', [E(r"(A \cup B)' = A' \cap B'", 'The complement of A union B equals A complement intersection B complement.'), V('Only the region outside both circles is shaded', shade=['u'])],
    ('Union-ஓட complement எடுத்தா, அது complements-ஓட intersection.', 'The complement of a union is the intersection of the complements.', 'long'),
    ('A-லயும் இல்ல, B-லயும் இல்ல. அந்த பகுதி.', 'It is the region in neither A nor B.', 'long')),
  C('Complement of an intersection', [E(r"(A \cap B)' = A' \cup B'", 'The complement of A intersection B equals A complement union B complement.'), V('Everything except the overlap is shaded', shade=['a', 'b', 'u'])],
    ('Intersection-ஓட complement எடுத்தா, அது complements-ஓட union.', 'The complement of an intersection is the union of the complements.', 'long'),
    ('Common பகுதியை தவிர மத்த எல்லாம்.', 'It is everything except the common part.', 'long')),
  C('Check with numbers', [E(EX, EXA), E(r"\begin{gathered} (A \cup B)' = \{6, 7, 8\} \\ A' = \{5, 6, 7, 8\},\ B' = \{1, 2, 6, 7, 8\} \\ A' \cap B' = \{6, 7, 8\} \end{gathered}", 'The complement of A union B is 6, 7, 8. A complement intersection B complement is also 6, 7, 8.')],
    ('A union B-ல இல்லாதது six, seven, eight.', 'Outside A union B: 6, 7, 8.', 'long'),
    ('A complement-க்கும் B complement-க்கும் common-உம் six, seven, eight. ரெண்டும் சமம்.', "A' and B' also share exactly 6, 7, 8. The two sides are equal.", 'long')),
  C('For set difference', [E(r'\begin{gathered} A - (B \cup C) = (A - B) \cap (A - C) \\ A - (B \cap C) = (A - B) \cup (A - C) \end{gathered}', 'A minus B union C equals A minus B intersection A minus C. A minus B intersection C equals A minus B union A minus C.'), V('The part of A outside both B and C', sets=3, shade=['a'])],
    ('Difference-க்கும் De Morgan laws இருக்கு.', "De Morgan's laws also work for set difference.", 'long'),
    ('Bracket-ஐ பிரிக்கும்போது, union intersection-ஆ மாறும். Intersection union-ஆ மாறும்.', 'When the bracket is opened, union becomes intersection and intersection becomes union.', 'long')))

# 1.9, certificates for one class's players: who played, then one match, two, three (Prabu, 2026-12-30)
cricket = {'Anu', 'Bala', 'Chitra', 'Esha'}
football = {'Bala', 'Chitra', 'Deepa'}
hockey = {'Chitra', 'Deepa', 'Esha', 'Farid', 'Gita'}
everyone = cricket | football | hockey
assert [len(cricket), len(football), len(hockey), len(everyone)] == [4, 3, 5, 7]
assert cricket | football == {'Anu', 'Bala', 'Chitra', 'Esha', 'Deepa'} and cricket & football == {'Bala', 'Chitra'}
assert football & hockey == {'Chitra', 'Deepa'} and cricket & hockey == {'Chitra', 'Esha'} and cricket & football & hockey == {'Chitra'}
assert 4 + 3 + 5 == 12 and 12 - 2 - 2 - 2 == 6 and 6 + 1 == len(everyone)
GAMES = {'a': 'Cricket', 'b': 'Football', 'c': 'Hockey'}
times = {s: sum(s in g for g in (cricket, football, hockey)) for s in everyone}
assert [sorted(s for s in everyone if times[s] == n) for n in (1, 2, 3)] == [['Anu', 'Farid', 'Gita'], ['Bala', 'Deepa', 'Esha'], ['Chitra']]
def games(alt, values, shade=()): return V(alt, sets=3, shade=shade, names=GAMES, values=values)
def nums(middle): return {**{k: '1' for k in ('a', 'b', 'c', 'ab', 'ac', 'bc')}, 'abc': middle}
two = {'a': 'Anu\nEsha', 'ab': 'Bala\nChitra', 'b': 'Deepa'}
NAMES3 = {'a': 'Anu', 'ab': 'Bala', 'abc': 'Chitra', 'bc': 'Deepa', 'ac': 'Esha', 'c': 'Farid\nGita'}

lesson('ch01-09-cardinality', '1.9 Counting with sets',
  C('Who played?', [{'type': 'table', 'head': ['Match', 'Players from our class', 'Count'], 'rows': [['Cricket', 'Anu, Bala, Chitra, Esha', '4'], ['Football', 'Bala, Chitra, Deepa', '3'], ['Hockey', 'Chitra, Deepa, Esha, Farid, Gita', '5']]}, games('All the players in three circles. Names in the shaded parts played in more than one match', NAMES3, ['ab', 'ac', 'bc', 'abc'])],
    ('நம்ம class-ல match விளையாடின ஒவ்வொருத்தருக்கும் ஒரு participation certificate. எத்தனை certificates வேணும்?', 'Everyone in our class who played gets a participation certificate. How many certificates do we need?'),
    ('ஒவ்வொரு team-லயும் பதினோரு பேர். ஆனா இங்க நம்ம class-ல இருந்து விளையாடினவங்க மட்டும் தான் இருக்காங்க.', 'Each team has eleven players, but this shows only the ones from our class.'),
    ('Table-ஐ பாருங்க: cricket-ல நாலு பேர், football-ல மூணு பேர், hockey-ல அஞ்சு பேர்.', 'Look at the table: 4 in cricket, 3 in football, 5 in hockey.'),
    ('சில பேர் ஒண்ணுக்கு மேல match விளையாடியிருக்காங்க. Diagram-ல shade பண்ணியிருக்கிற பகுதி அவங்க தான். அது தான் intersection.', 'Some played more than one match. They are in the shaded parts: the intersections.'),
    ('ஆனா ஒருத்தருக்கு ஒரே ஒரு certificate. அதனால ஒவ்வொருத்தரையும் ஒரு தடவை தான் எண்ணணும்.', 'But each student gets only one certificate, so we must count each student exactly once.')),
  C('Each match is a set', [
      E(r'\begin{array}{c} \text{Cricket: Anu, Bala, Chitra, Esha} \\ n(A) = 4 \end{array}', 'Cricket: Anu, Bala, Chitra, Esha. n of A equals 4.'),
      E(r'\begin{array}{c} \text{Football: Bala, Chitra, Deepa} \\ n(B) = 3 \end{array}', 'Football: Bala, Chitra, Deepa. n of B equals 3.'),
      E(r'\begin{array}{c} \text{Hockey: Chitra, Deepa, Esha, Farid, Gita} \\ n(C) = 5 \end{array}', 'Hockey: Chitra, Deepa, Esha, Farid, Gita. n of C equals 5.')],
    ('ஒவ்வொரு match-ம் ஒரு set. Cricket-ஐ A-ன்னு வெச்சுக்கலாம். அதுல நாலு பேர், அதனால n of A, நாலு.', 'Each match is a set. Call cricket A: four students, so n(A) is 4.'),
    ('Football B. அதுல மூணு பேர், அதனால n of B, மூணு.', 'Football is B: three students, so n(B) is 3.'),
    ('Hockey C. அதுல அஞ்சு பேர், அதனால n of C, அஞ்சு.', 'Hockey is C: five students, so n(C) is 5.')),
  C('Two matches', [V('Cricket and Football. Anu and Esha only cricket, Bala and Chitra in both, Deepa only football', names={'a': 'Cricket', 'b': 'Football'}, values=two), E(r'4 + 3 = 7 \;?', '4 plus 3 equals 7?')],
    ('இப்ப football-ஐயும் சேர்ப்போம். அதுல மூணு students.', 'Now add football, with three students.'),
    ('நாலும் மூணும் ஏழு. ஆனா பேர்களைப் பாருங்க: Anu, Bala, Chitra, Esha, Deepa. அஞ்சு students தான்.', 'Four plus three is seven. But look at the names: only five students.'),
    ('அப்போ ஏழு தப்பு. இதை சரி பண்ண, ஒரு rule வேணும்.', 'So seven is wrong. We need a rule to fix it.')),
  C('The rule for two sets', [
      E(r'\begin{array}{l} n(A \cup B) \\ = n(A) + n(B) - n(A \cap B) \end{array}', 'n of A union B equals n of A plus n of B minus n of A intersection B.'),
      E(r'\begin{array}{l} = 4 + 3 - 2 \\ = 5 \end{array}', 'n of A union B equals 4 plus 3 minus 2, which is 5.'),
      T('A = Cricket, B = Football'),
      V('The shared part is shaded: Bala and Chitra', shade=['ab'], names={'a': 'Cricket', 'b': 'Football'}, values=two)],
    ('Screen-ல முதல்ல formula: n of A union B, equal to, n of A, plus n of B, minus n of A intersection B. A cricket, B football.', 'First the formula: n(A union B) = n(A) + n(B) minus n(A intersection B). A is cricket, B is football.'),
    ('ஏன் கழிக்கணும்? Shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. Bala-வும் Chitra-வும் ரெண்டு list-லயும் இருக்காங்க.', 'Why subtract? Look at the shaded part. Bala and Chitra are on both lists.'),
    ('ரெண்டு list-லயும் இருக்கிற students தான் intersection.', 'Students who are on both lists are the intersection.'),
    ('அவங்களை ரெண்டு தடவை எண்ணிட்டோம். ஆனா ஒவ்வொருத்தருக்கும் ஒரே ஒரு certificate.', 'We counted these two twice, but each gets only one certificate.'),
    ('இப்ப numbers: நாலு, plus மூணு, minus ரெண்டு. அஞ்சு certificates.', 'Now the numbers: 4 plus 3 minus 2. Five certificates.')),
  C('The rule for three sets', [
      E(r'\begin{array}{l} n(A \cup B \cup C) \\ = n(A) + n(B) + n(C) \\ - n(A \cap B) - n(B \cap C) - n(A \cap C) \\ + n(A \cap B \cap C) \end{array}', 'n of A union B union C equals the three counts, minus each pair, plus all three.'),
      E(r'\begin{array}{l} = 4 + 3 + 5 \\ - 2 - 2 - 2 \\ + 1 \\ = 7 \end{array}', 'n of A union B union C equals 4 plus 3 plus 5, minus 2, 2 and 2, plus 1, which is 7.'),
      T('A = Cricket, B = Football, C = Hockey'),
      games('Every student written once in their region. The shared parts are shaded', NAMES3, ['ab', 'ac', 'bc', 'abc'])],
    ('மூணு matches-க்கும் formula: n of A, plus n of B, plus n of C. அப்புறம் ஒவ்வொரு pair-ஐயும் கழிக்கணும். கடைசியா, மூணுக்கும் common-ஆ இருக்கிறதை கூட்டணும்.', 'The formula for three matches: add the three, take away each pair, then add what is common to all three.'),
    ('முதல்ல கூட்டுவோம்: நாலு, மூணு, அஞ்சு. பன்னிரண்டு. இது ரொம்ப அதிகம்.', 'First add: 4, 3 and 5 make 12. That is too many.'),
    ('ஏன்னா, Bala, Deepa, Esha ரெண்டு matches விளையாடினாங்க, ரெண்டு தடவை எண்ணிட்டோம். Chitra மூணுலயும் இருக்காங்க, மூணு தடவை எண்ணிட்டோம்.', 'Bala, Deepa and Esha played two matches and were counted twice. Chitra played all three and was counted three times.'),
    ('அதனால pairs-ஐ கழிக்கிறோம். Cricket, football: Bala, Chitra. Football, hockey: Chitra, Deepa. Cricket, hockey: Chitra, Esha.', 'So take away the pairs. Cricket and football: Bala, Chitra. Football and hockey: Chitra, Deepa. Cricket and hockey: Chitra, Esha.'),
    ('பன்னிரண்டு minus ரெண்டு, minus ரெண்டு, minus ரெண்டு, ஆறு.', 'Twelve minus 2, 2 and 2 is 6.'),
    ('இப்ப Chitra-வை பாருங்க. மூணு தடவை எண்ணினோம். ஆனா மூணு pair-லயும் இருந்ததால, மூணு தடவை கழிச்சிட்டோம்.', 'Now look at Chitra: counted three times, but taken away three times, once with each pair.'),
    ('அது ஒரு தடவை அதிகமா கழிச்சது. Chitra-க்கு certificate-ஏ இல்லாம போச்சு!', 'That is one time too many: Chitra is left with no certificate!'),
    ('அதனால Chitra-வை ஒரு தடவை திரும்ப சேர்க்கணும்: ஆறும் ஒண்ணும், ஏழு. அது தான் formula-ல கடைசி plus.', 'So add Chitra back once: 6 plus 1 is 7. That is the last plus in the formula.'),
    ('Diagram-ல பேர்களை எண்ணிப் பாருங்க: ஏழு பேர். ஏழு certificates.', 'Count the names in the diagram: seven students, seven certificates.')))

# the script, for reading and approving before any voice audio is made
READ = {
 ('ch01-04-operations','Our example'): [(2, 'U-ல ஒண்ணுல இருந்து எட்டு வரை. A-ல one, two, three, four. B-ல three, four, five.', 'U is 1 to 8. A = {1, 2, 3, 4}. B = {3, 4, 5}.'), (3, 'Diagram-ல: A-ல மட்டும் one, two. நடுவுல three, four. B-ல மட்டும் five. வெளிய six, seven, eight.', 'In the diagram: only A has 1, 2; the middle has 3, 4; only B has 5; outside are 6, 7, 8.')],
 ('ch01-04-operations','Complement'): [(2, 'Diagram-ல shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. A-க்கு வெளிய இருக்கிற எல்லாம்.', 'Look at the shaded part: everything outside A.')],
 ('ch01-04-operations','Union'): [(1, 'Shade பண்ணியிருக்கிறதைப் பாருங்க, ரெண்டு circle-ம் முழுசா.', 'Look at the shading: both circles, completely.'), (3, 'A union B, equal to, one, two, three, four, five.', 'A union B = {1, 2, 3, 4, 5}.')],
 ('ch01-04-operations','Intersection'): [(1, 'Shade பண்ணியிருக்கிற நடுப் பகுதியைப் பாருங்க. A intersection B, equal to, three, four.', 'Look at the shaded middle. A intersection B = {3, 4}.')],
 ('ch01-05-difference','A minus B'): [(0, 'ஞாபகம் வெச்சுக்கோங்க: A-ல one, two, three, four. B-ல three, four, five.', 'Remember: A = {1, 2, 3, 4} and B = {3, 4, 5}.'), (2, 'Shade பண்ணியிருக்கிற பகுதி, B-ஐ தொடாத A.', 'The shaded part is the part of A outside B.')],
 ('ch01-05-difference','B minus A'): [(1, 'Shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. A-ஐ தொடாத B.', 'Look at the shaded part: B outside A.')],
 ('ch01-05-difference','Symmetric difference'): [(1, 'Shade பண்ணியிருக்கிறதைப் பாருங்க. ரெண்டு circle-ம், ஆனா நடுப் பகுதி இல்ல.', 'Look at the shading: both circles, but not the middle.'), (3, 'A symmetric difference B, equal to, one, two, five.', 'The symmetric difference is {1, 2, 5}.')],
 ('ch01-06-commutative','Commutative'): [(1, 'Screen-ல: A union B, equal to, B union A. A intersection B, equal to, B intersection A.', 'A union B = B union A. A intersection B = B intersection A.')],
 ('ch01-06-commutative','Difference is not'): [(1, 'Set one, two-ல இருந்து set two, three-ஐ எடுத்தா, one. மாத்தி எடுத்தா, three.', '{1, 2} - {2, 3} = {1}. The other way round gives {3}.')],
 ('ch01-06-commutative','Associative: union'): [(0, 'P-ல one, two. Q-ல two, three. R-ல three, four.', 'P = {1, 2}, Q = {2, 3}, R = {3, 4}.'), (2, 'P union Q முதல்ல செஞ்சாலும், Q union R முதல்ல செஞ்சாலும், one, two, three, four.', 'Joining P and Q first, or Q and R first, gives {1, 2, 3, 4}.')],
 ('ch01-06-commutative','Associative: intersection'): [(1, 'P intersection Q, அப்புறம் intersection R. அது P intersection, Q intersection R-க்கு சமம்.', '(P intersection Q) intersection R = P intersection (Q intersection R).')],
 ('ch01-07-distributive','Union over intersection'): [(2, 'Diagram-ல shade பண்ணியிருக்கிற பகுதியைப் பாருங்க: A முழுசும், கூட B-யும் C-யும் common-ஆ இருக்கிற பகுதியும்.', 'Look at the shaded part: all of A, plus where B and C overlap.')],
 ('ch01-07-distributive','Check with numbers'): [(0, 'A-ல one, two, three. B-ல three, four. C-ல three, five.', 'A = {1, 2, 3}, B = {3, 4}, C = {3, 5}.'), (3, 'A union B, one, two, three, four. A union C, one, two, three, five. Common, one, two, three.', 'A union B is {1,2,3,4}; A union C is {1,2,3,5}; common: {1,2,3}.')],
 ('ch01-07-distributive','Intersection over union'): [(1, 'Screen-ல: A intersection, B union C, equal to, A intersection B, union, A intersection C.', 'A intersection (B union C) = (A intersection B) union (A intersection C).'), (2, 'Shade பண்ணியிருக்கிறதைப் பாருங்க: A-ல, B அல்லது C தொடுற பகுதி.', 'Look at the shading: the parts of A that touch B or C.')],
 ('ch01-08-demorgan','Complement of a union'): [(1, 'Screen-ல: A union B, முழுசுக்கும் complement, equal to, A complement intersection B complement.', '(A union B) complement = A complement intersection B complement.'), (3, 'Diagram-ல shade பண்ணியிருக்கிறது, ரெண்டு circle-க்கும் வெளிய இருக்கிற பகுதி.', 'The shaded part is outside both circles.')],
 ('ch01-08-demorgan','Complement of an intersection'): [(1, 'Screen-ல: A intersection B-ஓட complement, equal to, A complement union B complement.', '(A intersection B) complement = A complement union B complement.'), (3, 'Shade பண்ணியிருக்கிறதைப் பாருங்க: நடுப் பகுதி மட்டும் வெள்ளையா இருக்கு.', 'Look at the shading: only the middle is left blank.')],
 ('ch01-08-demorgan','Check with numbers'): [(0, 'U-ல ஒண்ணுல இருந்து எட்டு வரை. A-ல one, two, three, four. B-ல three, four, five.', 'U is 1 to 8. A = {1, 2, 3, 4}. B = {3, 4, 5}.'), (2, 'A complement, five, six, seven, eight. B complement, one, two, six, seven, eight.', "A' = {5,6,7,8}. B' = {1,2,6,7,8}.")],
 ('ch01-08-demorgan','For set difference'): [(1, 'Screen-ல முதல் line: A minus, B union C, equal to, A minus B, intersection, A minus C.', 'A - (B union C) = (A - B) intersection (A - C).'), (2, 'ரெண்டாவது line: A minus, B intersection C, equal to, A minus B, union, A minus C.', 'A - (B intersection C) = (A - B) union (A - C).'), (3, 'Shade பண்ணியிருக்கிற பகுதி, முதல் line-க்கு: B-யும் C-யும் தொடாத A.', 'The shading shows the first line: A outside both B and C.')],
}
# a card that shows maths or shading has to be heard too (1.9 reads its own)
for lid, _, cards, _ in LESSONS:
    for card in cards:
        key = (lid, card[0])
        if lid not in ('ch01-01-sets', 'ch01-02-types', 'ch01-03-subsets', 'ch01-09-cardinality') and any(b['type'] == 'equation' or b.get('shade') for b in card[1]):
            assert key in READ, key

def heard(lid, title, phrases):
    out = list(phrases)
    key = (lid, title)
    for after, spoken, read in sorted(READ.get(key, []), key=lambda r: -r[0]):
        out.insert(after, (spoken, read))
    return out

root = pathlib.Path(__file__).resolve().parents[1]
for lid, title, cards, variant_of in LESSONS:
    out = {'id': lid, 'version': 1, 'title': title, 'voice': {'provider': 'sarvam', 'speaker': 'default', 'pace': 0.9}, 'cards': []}
    if variant_of: out['variantOf'] = variant_of
    n = 0
    for ci, (ctitle, blocks, phrases, why) in enumerate(cards, 1):
        card = {'id': f'c{ci}', 'title': ctitle, 'blocks': [], 'phrases': []}
        for bi, b in enumerate(blocks, 1):
            card['blocks'].append({'id': f'c{ci}-b{bi}', **b})
        for p in heard(lid, ctitle, [*phrases, *why]):
            n += 1
            card['phrases'].append({'id': f'p{n}', 'spoken': p[0], 'read': p[1], 'pause': p[2] if len(p) > 2 else 'long'})
        out['cards'].append(card)
    (root / lid).mkdir(exist_ok=True)
    (root / lid / 'lesson.source.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print(len(LESSONS), 'lessons,', sum(len(c) for _, _, c, _ in LESSONS), 'cards,', sum(len(p[0]) for _, _, c, _ in LESSONS for _, _, ps, why in c for p in [*ps, *why]), 'spoken characters')

nine = next(c for i, _, c, _ in LESSONS if i == 'ch01-09-cardinality')
(pathlib.Path(__file__).parent / '1.9-script.md').write_text('# 1.9 spoken script\n' + ''.join(
    f'\n## {n}. {title}\n\n' + ''.join(f'- {p[0]}\n  - {p[1]}\n' for p in phrases) for n, (title, _, phrases, _) in enumerate(nine, 1)))
