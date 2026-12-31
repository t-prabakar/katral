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

lesson('ch01-01-sets', '1.1 What is a set?',
  C('A well-defined collection', [T('A set is a well-defined collection of objects.')],
    ('Set அப்படின்னா, well-defined ஆன ஒரு collection.', 'A set is a well-defined collection of objects.', 'long'),
    ('Well-defined அப்படின்னா, ஒரு object உள்ள இருக்கா, இல்லையான்னு சந்தேகம் இல்லாம சொல்ல முடியணும்.', 'Well-defined means we can say without doubt whether an object belongs.', 'long')),
  C('Set or not?', [T('Set: days of the week\nNot a set: good singers')],
    ('வாரத்துல இருக்கிற நாட்கள் ஒரு set. எல்லாருக்கும் ஒரே பதில் தான்.', 'The days of the week form a set: everyone gets the same answer.', 'long'),
    ('ஆனா, நல்ல பாடகர்கள் அப்படிங்கிறது set இல்ல.', 'But "good singers" is not a set.', 'short'),
    ('ஏன்னா, யார் நல்லா பாடுறாங்கன்னு ஒவ்வொருத்தரும் வேற மாதிரி சொல்லுவாங்க.', 'People disagree about who sings well.', 'long')),
  C('Elements', [E(r'\begin{gathered} A = \{2, 3, 5, 7\} \\ 3 \in A,\quad 6 \notin A \end{gathered}', 'A is the set 2, 3, 5, 7. 3 belongs to A. 6 does not belong to A.')],
    ('Set-ல இருக்கிற ஒவ்வொரு object-ஐயும் element-ன்னு சொல்லுவோம்.', 'Each object in a set is called an element.', 'long'),
    ('Three, A-ல இருக்கு. அதனால three belongs to A.', '3 is in A, so 3 belongs to A.', 'long'),
    ('Six, A-ல இல்ல. அதனால six does not belong to A.', '6 is not in A, so 6 does not belong to A.', 'long')),
  C('Three ways to write a set', [T('Descriptive: even numbers below 10'), E(r'\begin{gathered} \{x : x \text{ is even}, x < 10, x \in \mathbb{N}\} \\ \{2, 4, 6, 8\} \end{gathered}', 'Set builder form: x such that x is an even natural number less than 10. Roster form: 2, 4, 6, 8.')],
    ('ஒரு set-ஐ மூணு விதமா எழுதலாம்.', 'A set can be written in three ways.', 'long'),
    ('வார்த்தைகள்ல சொன்னா, அது descriptive form.', 'In words: descriptive form.', 'short'),
    ('ஒரு rule வெச்சு எழுதினா, அது set builder form.', 'With a rule: set builder form.', 'short'),
    ('எல்லா elements-ஐயும் list பண்ணினா, அது roster form.', 'Listing every element: roster form.', 'long')),
  C('Write each element once', [E(r'\text{BANANA} \rightarrow \{B, A, N\}', 'The letters of BANANA give the set B, A, N.')],
    ('BANANA-ல இருக்கிற letters-ஐ set-ஆ எழுதலாம்.', 'Write the letters of BANANA as a set.', 'short'),
    ('ஒரு element-ஐ ஒரு தடவை தான் எழுதணும். அதனால B, A, N.', 'Each element is written once: B, A, N.', 'long'),
    ('Order மாறினாலும் set மாறாது.', 'Changing the order does not change the set.', 'long')))

lesson('ch01-02-types', '1.2 Types of sets',
  C('Empty and singleton', [E(r'\begin{gathered} \varnothing = \{\ \} \\ \{x : 3 < x < 5, x \in \mathbb{N}\} = \{4\} \end{gathered}', 'The empty set is a pair of empty brackets. Natural numbers between 3 and 5 give the set containing only 4.')],
    ('Element எதுவுமே இல்லாத set-க்கு empty set-ன்னு பேரு.', 'A set with no elements is the empty set.', 'long'),
    ('ஒரே ஒரு element மட்டும் இருந்தா, அது singleton set.', 'A set with exactly one element is a singleton set.', 'long')),
  C('Finite and infinite', [E(r'\begin{gathered} \{1, 2, 3, 4\} \text{ is finite} \\ \{5, 10, 15, \ldots\} \text{ is infinite} \end{gathered}', '1, 2, 3, 4 is a finite set. 5, 10, 15 and so on is an infinite set.')],
    ('Elements-ஐ எண்ணி முடிக்க முடிஞ்சா, அது finite set.', 'If we can finish counting the elements, the set is finite.', 'long'),
    ('எண்ணி முடிக்கவே முடியலன்னா, அது infinite set.', 'If the counting never ends, it is infinite.', 'long')),
  C('Cardinal number', [E(r'A = \{1, 2, 3, 4, 5\},\quad n(A) = 5', 'A has 1 to 5, so n of A equals 5.')],
    ('ஒரு finite set-ல எத்தனை elements இருக்கோ, அது தான் அதோட cardinal number.', 'The number of elements in a finite set is its cardinal number.', 'long'),
    ('அதை n of A-ன்னு எழுதுவோம். இங்க n of A, five.', 'We write it n(A). Here n(A) is 5.', 'long')),
  C('Equal and equivalent', [E(r'\begin{gathered} \{1, 2, 3\} = \{3, 2, 1\} \\ \{p, q\} \approx \{4, 5\} \end{gathered}', '1, 2, 3 equals 3, 2, 1. The set p, q is equivalent to the set 4, 5.')],
    ('ரெண்டு set-லயும் அதே elements இருந்தா, அவை equal sets.', 'Sets with exactly the same elements are equal.', 'long'),
    ('Elements-ஓட எண்ணிக்கை மட்டும் சமமா இருந்தா, அவை equivalent sets.', 'Sets with the same number of elements are equivalent.', 'long'),
    ('Equal sets எல்லாம் equivalent தான். ஆனா equivalent sets equal-ஆ இருக்கணும்னு அவசியம் இல்ல.', 'Equal sets are equivalent, but equivalent sets need not be equal.', 'long')))

lesson('ch01-03-subsets', '1.3 Subsets and power sets',
  C('Universal set and subset', [E(r'\begin{gathered} A \subseteq B \\ \{1\} \subseteq \{1, 2, 3\} \end{gathered}', 'A is a subset of B. The set 1 is a subset of 1, 2, 3.')],
    ('நாம பேசுற எல்லா elements-ம் இருக்கிற பெரிய set, universal set. அதை U-ன்னு எழுதுவோம்.', 'The universal set U holds every element we are discussing.', 'long'),
    ('A-ல இருக்கிற ஒவ்வொரு element-ம் B-லயும் இருந்தா, A is a subset of B.', 'If every element of A is also in B, A is a subset of B.', 'long')),
  C('Proper subset', [E(r'\{1, 2\} \subset \{1, 2, 3\}', '1, 2 is a proper subset of 1, 2, 3.')],
    ('A, B-யோட subset. ஆனா A-வும் B-யும் equal இல்லன்னா, A is a proper subset of B.', 'A subset that is not equal to B is a proper subset.', 'long'),
    ('ஒவ்வொரு set-ம் தனக்கே subset. Empty set எல்லா set-க்கும் subset.', 'Every set is a subset of itself. The empty set is a subset of every set.', 'long')),
  C('Disjoint and overlapping', [V('Two sets A and B with a shaded common part', shade=['ab'])],
    ('ரெண்டு set-க்கும் common element எதுவும் இல்லன்னா, அவை disjoint sets.', 'With no common element, two sets are disjoint.', 'long'),
    ('ஒண்ணாவது common-ஆ இருந்தா, அவை overlapping sets.', 'With at least one common element, they are overlapping.', 'long')),
  C('Power set', [E(r'\begin{gathered} A = \{a, b\} \\ P(A) = \{\varnothing, \{a\}, \{b\}, \{a, b\}\} \end{gathered}', 'A is a, b. The power set of A contains the empty set, a, b, and a b.')],
    ('ஒரு set-ஓட எல்லா subsets-ஐயும் சேர்த்து வெச்சா, அது power set.', 'The set of all subsets of A is its power set.', 'long'),
    ('A-ல ரெண்டு elements. Subsets நாலு.', 'A has 2 elements and 4 subsets.', 'long')),
  C('How many subsets?', [E(r'\begin{gathered} n(A) = m \Rightarrow n[P(A)] = 2^{m} \\ \text{proper subsets} = 2^{m} - 1 \end{gathered}', 'If A has m elements, it has 2 to the power m subsets, and 2 to the power m minus 1 proper subsets.')],
    ('A-ல m elements இருந்தா, subsets எண்ணிக்கை two to the power m.', 'With m elements there are 2 to the power m subsets.', 'long'),
    ('அதுல அந்த set-ஐயே விட்டுட்டா, proper subsets கிடைக்கும்.', 'Leave out the set itself to count proper subsets.', 'long'),
    ('மூணு elements இருந்தா, எட்டு subsets, ஏழு proper subsets.', 'For 3 elements: 8 subsets, 7 proper subsets.', 'long')))

# ---- second version of 1.3: everyday picture first, with the reasons explained as part of the lesson ----
base = {c[0]: c for c in LESSONS[2][2]}
def again(title, *because):
    c = base[title]
    return C(title, c[1], *c[2], because=because)

assert len(subsets({'pen', 'book'})) == 4
lesson('ch01-03-subsets-why', '1.3 Subsets and power sets (explained)',
  C('Start with a pen and a book', [E(r'\{\text{pen}, \text{book}\}', 'A set with a pen and a book.')],
    ('உங்ககிட்ட ஒரு pen-உம் ஒரு book-உம் இருக்குன்னு வெச்சுக்கோங்க.', 'Suppose you have a pen and a book.'),
    ('இதுல இருந்து சிலதை எடுத்து ஒரு புது set பண்ணலாம்.', 'You can pick some of them to make a new set.', 'short'),
    ('அந்த புது set-க்கு பேரு தான் subset.', 'That new set is called a subset.'),
    because=[
    ('Sub அப்படின்னா, உள்ள இருக்கிற ஒரு பகுதின்னு அர்த்தம்.', '"Sub" means a part that sits inside something.'),
    ('அதனால subset-ல இருக்கிற எல்லாமே பெரிய set-ல இருந்து தான் வந்திருக்கணும்.', 'So everything in a subset must come from the bigger set.')]),
  C('Four choices', [E(r'\begin{gathered} \{\text{pen}\},\ \{\text{book}\} \\ \{\text{pen}, \text{book}\},\ \varnothing \end{gathered}', 'The subsets are: pen, book, both pen and book, and the empty set.')],
    ('Pen மட்டும் எடுக்கலாம். Book மட்டும் எடுக்கலாம்.', 'Take only the pen, or only the book.'),
    ('ரெண்டையும் எடுக்கலாம். எதுவுமே எடுக்காமலும் இருக்கலாம்.', 'Take both, or take nothing.'),
    ('ஆக மொத்தம் நாலு subsets.', 'That gives four subsets.'),
    because=[
    ('ஏன் ரெண்டையும் எடுத்தா அதுவும் subset? அதுல இருக்கிற எல்லாமே நம்ம set-ல இருக்கு.', 'Why is taking both a subset? Everything in it is in our set.'),
    ('அதனால, ஒவ்வொரு set-ம் தனக்கே subset.', 'So every set is a subset of itself.'),
    ('ஏன் எதுவுமே எடுக்காததும் subset? எடுத்ததுல, set-ல இல்லாத பொருள் ஒண்ணு கூட இல்ல.', 'Why is taking nothing a subset? Nothing you took is from outside the set.'),
    ('அதனால, empty set எல்லா set-க்கும் subset.', 'So the empty set is a subset of every set.')]),
  again('Universal set and subset',
    ('Universal அப்படின்னா, எல்லாத்தையும் உள்ளடக்கியதுன்னு அர்த்தம். ஆனா நாம பேசுற விஷயத்துக்குள்ள மட்டும் தான்.', '"Universal" means it includes everything, but only for the topic we are discussing.'),
    ('வகுப்பு பத்தி பேசினா, வகுப்புல இருக்கிற எல்லாரும் U.', 'If we are talking about your class, U is everyone in the class.')),
  again('Proper subset',
    ('Proper subset-ல, பெரிய set-ல இருக்கிற ஒரு element-ஆவது விட்டுப் போயிருக்கும்.', 'A proper subset leaves out at least one element of the bigger set.'),
    ('Pen, book example-ல, ரெண்டையும் எடுத்த set மட்டும் proper subset இல்ல.', 'With the pen and book, only the set with both is not proper.')),
  again('Disjoint and overlapping',
    ('Disjoint அப்படின்னா, ஒண்ணோட ஒண்ணு சேராம தனியா இருக்கிறது.', '"Disjoint" means not joined: the two stand apart.'),
    ('Overlap அப்படின்னா, ஒண்ணு மேல ஒண்ணு வர்றது. அந்த பகுதில common elements இருக்கும்.', '"Overlap" means one lies over the other; the common elements sit there.')),
  again('Power set',
    ('Power set-ங்கிறது, subsets எல்லாத்தையும் வெச்சிருக்கிற ஒரு set.', 'A power set is a set whose elements are themselves sets.'),
    ('Pen, book-க்கு நாம பார்த்த நாலு subsets தான் அதோட power set.', 'For the pen and book, it holds the four subsets we found.')),
  again('How many subsets?',
    ('ஒவ்வொரு element-க்கும் ரெண்டு choice இருக்கு. எடுக்கலாம், இல்ல விடலாம்.', 'Each element gives two choices: take it or leave it.'),
    ('ரெண்டு elements-க்கு, two into two, நாலு. மூணு elements-க்கு, two into two into two, எட்டு.', 'For 2 elements: 2 times 2 is 4. For 3: 2 times 2 times 2 is 8.'),
    ('அதனால தான் two to the power m.', 'That is why the count is 2 to the power m.')),
  variant_of='ch01-03-subsets')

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
  C('One match', [V('One set, Cricket, with Anu, Bala, Chitra and Esha', sets=1, names={'a': 'Cricket'}, values={'a': 'Anu, Bala\nChitra, Esha'}), E(r'n(\text{Cricket}) = 4', 'n of Cricket equals 4')],
    ('முதல்ல cricket மட்டும் பார்ப்போம்.', 'First look at cricket alone.'),
    ('Cricket ஒரு set. அதுல நாலு students: Anu, Bala, Chitra, Esha. அதனால நாலு certificates.', 'Cricket is a set with four students: Anu, Bala, Chitra, Esha. So that is four certificates.'),
    ('இதை n of Cricket equal to four-ன்னு எழுதுவோம்.', 'We write this as n of Cricket equals 4.')),
  C('Two matches', [V('Cricket and Football. Anu and Esha only cricket, Bala and Chitra in both, Deepa only football', names={'a': 'Cricket', 'b': 'Football'}, values=two), E(r'4 + 3 = 7 \;?', '4 plus 3 equals 7?')],
    ('இப்ப football-ஐயும் சேர்ப்போம். அதுல மூணு students.', 'Now add football, with three students.'),
    ('நாலும் மூணும் ஏழு. ஆனா பேர்களைப் பாருங்க: Anu, Bala, Chitra, Esha, Deepa. அஞ்சு students தான்.', 'Four plus three is seven. But look at the names: only five students.')),
  C('Intersection', [V('The shared part is shaded: Bala and Chitra', shade=['ab'], names={'a': 'Cricket', 'b': 'Football'}, values=two), E(r'7 - 2 = 5', '7 minus 2 equals 5')],
    ('ஏன்? Shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. Bala-வும் Chitra-வும் ரெண்டு list-லயும் இருக்காங்க.', 'Why? Look at the shaded part. Bala and Chitra are on both lists.'),
    ('ரெண்டு list-லயும் இருக்கிற students தான் intersection.', 'Students who are on both lists are called the intersection.'),
    ('அவங்களை ரெண்டு தடவை எண்ணிட்டோம். ஆனா ஒவ்வொருத்தருக்கும் ஒரே ஒரு certificate.', 'We counted these two twice, but each gets only one certificate.'),
    ('அதனால ரெண்டை கழிங்க: ஏழு minus ரெண்டு, அஞ்சு.', 'So take away two: seven minus two is five.')),
  C('The rule for two sets', [V('The same two sets', shade=['ab'], names={'a': 'Cricket', 'b': 'Football'}, values=two), T('Add the two matches, then take away those counted twice.'), E(r'\begin{aligned} n(A \cup B) &= n(A) + n(B) \\ &\quad - n(A \cap B) \end{aligned}', 'n of A union B equals n of A plus n of B minus n of A intersection B.')],
    ('ரெண்டு matches-ஐயும் கூட்டுங்க, அப்புறம் ரெண்டு தடவை எண்ணினவங்களை கழிங்க.', 'Add the two matches, then take away the students counted twice.'),
    ('A cricket, B football. Screen-ல: n of A union B, equal to, n of A, plus n of B, minus n of A intersection B.', 'A is cricket, B is football: n(A union B) = n(A) + n(B) minus n(A intersection B).')),
  C('Three matches', [games('Numbers show how many times each region is counted', {'a': '1', 'b': '1', 'c': '1', 'ab': '2', 'ac': '2', 'bc': '2', 'abc': '3'}), E(r'4 + 3 + 5 = 12', '4 plus 3 plus 5 equals 12')],
    ('இப்ப hockey-ஐயும் சேர்ப்போம், அஞ்சு students. நாலு, மூணு, அஞ்சு கூட்டினா பன்னிரண்டு.', 'Now add hockey, with five students. Four plus three plus five is twelve.'),
    ('இது ரொம்ப அதிகம். யாரை எத்தனை தடவை எண்ணினோம்னு பார்ப்போம். Diagram-ல இருக்கிற number அதைத் தான் சொல்லுது.', "That is too many, so let's see who we repeated. The numbers in the diagram show how many times."),
    ('Anu, Farid, Gita: ஒரு match தான். ஒரு தடவை எண்ணினோம். சரி.', 'Anu, Farid, Gita: one match, counted once. Correct.'),
    ('Bala, Deepa, Esha: ரெண்டு matches. ரெண்டு தடவை எண்ணினோம்.', 'Bala, Deepa, Esha: two matches, counted twice.'),
    ('Chitra: மூணு matches-லயும் இருக்காங்க. மூணு தடவை எண்ணினோம்.', 'Chitra: all three matches, counted three times.')),
  C('Take away the shared students', [games('The shared parts are shaded. Every region shows 1 except the middle, which shows 0', nums('0'), ['ab', 'ac', 'bc', 'abc']), E(r'12 - 2 - 2 - 2 = 6', '12 minus 2 minus 2 minus 2 equals 6')],
    ('Cricket, football ரெண்டுலயும் ரெண்டு பேர்: Bala, Chitra.', 'Cricket and football share two: Bala and Chitra.'),
    ('Football, hockey ரெண்டுலயும் ரெண்டு பேர்: Chitra, Deepa.', 'Football and hockey share two: Chitra and Deepa.'),
    ('Cricket, hockey ரெண்டுலயும் ரெண்டு பேர்: Chitra, Esha.', 'Cricket and hockey share two: Chitra and Esha.'),
    ('Shade பண்ணியிருக்கிற பகுதிகளை கழிப்போம்: பன்னிரண்டு minus ரெண்டு, minus ரெண்டு, minus ரெண்டு, ஆறு.', 'Take away the shaded overlaps: twelve minus two, two and two is six.')),
  C('Someone is missing', [games('The middle is shaded and now shows 1', nums('1'), ['abc']), E(r'6 + 1 = 7', '6 plus 1 equals 7')],
    ('Bala, Deepa, Esha இப்ப ஒரு தடவை. சரி.', 'Bala, Deepa and Esha are now counted once. Good.'),
    ('ஆனா Chitra-வை மூணு தடவை எண்ணி, மூணு தடவை கழிச்சிட்டோம். Chitra-க்கு certificate-ஏ இல்ல!', 'But Chitra was counted three times and taken away three times, so Chitra gets no certificate!'),
    ('Shade பண்ணியிருக்கிற நடுப் பகுதியைப் பாருங்க. Chitra-வை திரும்ப சேருங்க: ஆறும் ஒண்ணும், ஏழு.', 'Look at the shaded middle. Add Chitra back: six plus one is seven.')),
  C('The rule for three sets', [E(r'\begin{gathered} n(A \cup B \cup C) \\[8pt] = n(A) + n(B) + n(C) \\ (4 + 3 + 5) \\[8pt] - n(A \cap B) - n(B \cap C) - n(A \cap C) \\ (-\,2 - 2 - 2) \\[8pt] + n(A \cap B \cap C) \\ (+\,1) \\[8pt] = 7 \end{gathered}', 'n of A union B union C equals the three matches 4, 3 and 5, minus the three pairs 2, 2 and 2, plus all three 1, which is 7.'), games('Each student written once in their region', NAMES3)],
    ('பேர்களை எண்ணிப் பாருங்க: Anu, Bala, Chitra, Deepa, Esha, Farid, Gita. ஏழு.', 'Count the names: Anu, Bala, Chitra, Deepa, Esha, Farid, Gita. Seven.'),
    ('A cricket, B football, C hockey. முதல்ல: n of A, plus n of B, plus n of C. நாலு, மூணு, அஞ்சு.', 'A is cricket, B football, C hockey. First add the three matches: 4, 3, 5.'),
    ('அப்புறம்: minus n of A intersection B, minus n of B intersection C, minus n of A intersection C. ரெண்டு, ரெண்டு, ரெண்டு.', 'Then take away each pair: 2, 2, 2.'),
    ('கடைசியா: plus n of A intersection B intersection C. ஒண்ணு. Answer ஏழு.', 'Last, add back those in all three: 1. The answer is 7.'),
    ('ரெண்டு sets-க்கு செஞ்சதே தான், ஒரு step அதிகம்.', 'It is the same idea as for two sets, with one more step.')))

# the script, for reading and approving before any voice audio is made
READ = {
 ('ch01-01-sets','Elements'): [(1, 'Screen-ல பாருங்க: set A-ல two, three, five, seven. Three belongs to A. Six does not belong to A.', 'A = {2, 3, 5, 7}. 3 belongs to A. 6 does not belong to A.')],
 ('ch01-01-sets','Three ways to write a set'): [(4, 'Screen-ல: set of x, such that x ஒரு even natural number, பத்தை விட சின்னது. Roster form-ல: two, four, six, eight.', 'x such that x is an even natural number below 10. Roster form: {2, 4, 6, 8}.')],
 ('ch01-01-sets','Write each element once'): [(2, 'Screen-ல: BANANA-ல இருந்து B, A, N அப்படிங்கிற set.', 'From BANANA we get the set {B, A, N}.')],
 ('ch01-02-types','Empty and singleton'): [(1, 'Screen-ல உள்ள ஒண்ணுமே இல்லாத bracket, empty set.', 'The empty brackets on the screen are the empty set.'), (3, 'கீழ பாருங்க: மூணுக்கும் அஞ்சுக்கும் நடுவுல இருக்கிற natural number, four மட்டும் தான்.', 'Below: the only natural number between 3 and 5 is 4.')],
 ('ch01-02-types','Finite and infinite'): [(2, 'Screen-ல: one, two, three, four, finite. Five, ten, fifteen, போய்க்கிட்டே இருக்கு, infinite.', '{1, 2, 3, 4} is finite. {5, 10, 15, ...} goes on: infinite.')],
 ('ch01-02-types','Cardinal number'): [(0, 'Screen-ல: set A-ல one, two, three, four, five.', 'Set A is {1, 2, 3, 4, 5}.')],
 ('ch01-02-types','Equal and equivalent'): [(1, 'Screen-ல: one, two, three, equal to, three, two, one.', '{1, 2, 3} = {3, 2, 1}.'), (3, 'p, q, equivalent to, four, five. ரெண்டுலயும் ரெண்டு elements.', '{p, q} is equivalent to {4, 5}: two elements each.')],
 ('ch01-03-subsets','Universal set and subset'): [(2, 'Screen-ல: set one, subset or equal to, set one, two, three.', '{1} is a subset of {1, 2, 3}.')],
 ('ch01-03-subsets','Proper subset'): [(1, 'Screen-ல: set one, two, proper subset of, set one, two, three.', '{1, 2} is a proper subset of {1, 2, 3}.')],
 ('ch01-03-subsets','Disjoint and overlapping'): [(2, 'Diagram-ல shade பண்ணியிருக்கிற பகுதியைப் பாருங்க. அது ரெண்டு set-க்கும் common.', 'Look at the shaded part of the diagram: it is common to both sets.')],
 ('ch01-03-subsets','Power set'): [(2, 'Screen-ல: P of A-ல, empty set, set a, set b, set a b.', 'P(A) has the empty set, {a}, {b} and {a, b}.')],
 ('ch01-03-subsets','How many subsets?'): [(2, 'Screen-ல: proper subsets எண்ணிக்கை, two to the power m, minus one.', 'Number of proper subsets: 2 to the power m, minus 1.')],
 ('ch01-03-subsets-why','Start with a pen and a book'): [(1, 'Screen-ல பாருங்க: pen, book ரெண்டும் இருக்கிற set.', 'On the screen: the set with a pen and a book.')],
 ('ch01-03-subsets-why','Four choices'): [(3, 'Screen-ல அந்த நாலும் இருக்கு: pen, book, ரெண்டும், empty set.', 'All four are on the screen: pen, book, both, and the empty set.')],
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
        key = ('ch01-03-subsets' if lid == 'ch01-03-subsets-why' and ('ch01-03-subsets', card[0]) in READ else lid, card[0])
        if lid != 'ch01-09-cardinality' and any(b['type'] == 'equation' or b.get('shade') for b in card[1]):
            assert key in READ, key

def heard(lid, title, phrases):
    out = list(phrases)
    key = (lid, title) if (lid, title) in READ else ('ch01-03-subsets', title) if lid == 'ch01-03-subsets-why' else None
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
