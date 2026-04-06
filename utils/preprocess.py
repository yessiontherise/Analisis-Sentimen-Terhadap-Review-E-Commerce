import re
import string
from nltk.corpus import stopwords

normalization_dict = {
    # Indonesian slang
    "bgt": "banget", "bngt": "banget", "bgtt": "banget",
    "bnyk": "banyak", "byk": "banyak",
    "gpp": "gapapa", "ga": "tidak", "gak": "tidak",
    "ngga": "tidak", "nggak": "tidak", "tdk": "tidak",
    "tpi": "tapi", "tp": "tapi",
    "jg": "juga", "dr": "dari",
    "mksh": "makasih", "thx": "makasih",
    "udh": "sudah", "sdh": "sudah",
    "kcw": "kecewa", "kecwa": "kecewa",
    "psn": "pesan", "dtg": "datang",
    "kureng": "kurang", "krg": "kurang",

    # Extra Indo
    "mantul": "mantap", "mntp": "mantap",
    "meh": "biasa", "zonk": "buruk",
    "mayan": "lumayan", "lmyan": "lumayan",
    "bgs": "bagus", "bgus": "bagus",

    # English slang
    "ok": "okay", "okayyy": "okay",
    "gg": "good", "lol": "", "lmao": "",
    "wtf": "", "idk": "dont_know",
    "bad": "buruk", "worst": "buruk",
    "worse": "buruk", "awful": "buruk",
    "terrible": "buruk", "broken": "rusak",

    # Gen Z filler
    "wkwk": "", "wkwkwk": "", "wk": "",
    "haha": "", "hahaha": "",
    "anjay": "", "anj": "",
}

negasi = {
    "tidak", "gak", "ga", "nggak", "ngga",
    "bukan", "tak", "tdk", "no", "not", "never"
}

stop_id = set(stopwords.words("indonesian"))
stop_en = set(stopwords.words("english"))
stop_all = stop_id.union(stop_en)

negative_words = {
    "tidak", "gak", "ga", "nggak", "ngga",
    "buruk", "jelek", "rusak", "kecewa",
    "bad", "terrible", "awful", "broken", "not", "no"
}

stop_all_fixed = stop_all - negative_words

def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()

    # Normalisasi slang
    words = [normalization_dict.get(w, w) for w in text.split()]
    text = " ".join(words)

    # Negasi
    words = text.split()
    new_words = []
    skip = False
    for i in range(len(words)):
        if words[i] in negasi and i + 1 < len(words):
            new_words.append(words[i] + "_" + words[i+1])
            skip = True
        else:
            if skip:
                skip = False
                continue
            new_words.append(words[i])

    text = " ".join(new_words)

    # Stopwords
    text = " ".join([w for w in text.split() if w not in stop_all_fixed])
    return text
