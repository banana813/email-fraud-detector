# Imports (data stuff)
import os          # talk to the computer's file system
import tarfile     # SpamAssassin downloads as .tar.bz2
import urllib.request  # lets us download the dataset
import re          # regex for cleaning text
import joblib      # save/load trained model

# Imports (ml stuff)
from sklearn.feature_extraction.text import TfidfVectorizer  # turns words into numbers
from sklearn.linear_model import LogisticRegression          # main classifier
from sklearn.pipeline import Pipeline                        # chain steps together
from sklearn.model_selection import train_test_split         # train vs test split
from sklearn.metrics import accuracy_score, classification_report #see how well our model is doing

# SpamAssassin URLs (ONLY data we're using)
dataurls = {
    "real": "https://spamassassin.apache.org/old/publiccorpus/20030228_easy_ham.tar.bz2",
    "spam": "https://spamassassin.apache.org/old/publiccorpus/20030228_spam.tar.bz2"
}

# Download amd extract data
def downloadunzip(url, folder):
    filename = url.split("/")[-1]

    # download only if we don't already have it
    if not os.path.exists(filename):
        print("Downloading", filename)
        urllib.request.urlretrieve(url, filename)

    # extract only if folder doesn't exist yet
    if not os.path.exists(folder):
        print("Extracting", filename)
        tarfile.open(filename, "r:bz2").extractall(folder)


downloadunzip(dataurls["real"], "easy_ham")
downloadunzip(dataurls["spam"], "spam")

# Load emails from folders
# label: 0 = valid, 1 = fraud
def load_emails(folder, label):
    data = []

    for root, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            try:    
                data.append((open(path, "r", encoding="latin-1").read(), label))
            except:
                pass  # skip broken files

    return data


real_emails = load_emails("easy_ham", 0)
spam_emails = load_emails("spam", 1)

emails = real_emails + spam_emails
print("Total emails loaded:", len(emails))


# Text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)     # remove links
    text = re.sub(r"\S+@\S+", "", text)     # remove email addresses
    text = re.sub(r"[^a-z\s]", "", text)    # remove punctuation/numbers
    text = re.sub(r"\s+", " ", text).strip()
    return text

# split into text and answers
x = [clean_text(e[0]) for e in emails]
y = [e[1] for e in emails]

#split into training and testing data
xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.2, random_state=19)


# Real model steps
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),  # single words + short phrases
        min_df=3             # ignore super rare junk
    )),
    ("clf", LogisticRegression(
        class_weight="balanced",  # spam is rarer than real
        max_iter=500
    ))
])


# Train or load model
MODEL_FILE = "spam_model.joblib"

if os.path.exists(MODEL_FILE):
    print("Loading saved model...")
    model = joblib.load(MODEL_FILE)
else:
    print("Training model...")
    model.fit(xtrain, ytrain)
    joblib.dump(model, MODEL_FILE)

# Test Model
predictions = model.predict(xtest)
print("\nModel accuracy:", accuracy_score(ytest, predictions))
print(classification_report(ytest, predictions, target_names=["Valid", "Fraud"]))