import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle


def main():
	# Load dataset (expects diabetes.csv in the same folder)
	df = pd.read_csv('diabetes.csv')

	X = df[['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age']]
	y = df['Outcome']

	X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

	model = LogisticRegression(max_iter=1000)
	model.fit(X_train, y_train)

	# Save trained model to model.pkl
	with open('model.pkl', 'wb') as f:
		pickle.dump(model, f)

	print('Model trained and saved to model.pkl')
	print('Train accuracy:', model.score(X_train, y_train))
	print('Test accuracy:', model.score(X_test, y_test))


if __name__ == '__main__':
	main()

