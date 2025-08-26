build:
	pip3 install -r requirements.txt

main:
	clear
	python3 mainapp.py

string:
	clear 
	python3 stringapp.py

types:
	clear
	python3 types.py

trycatch:
	clear
	python3 trycatch.py

maths:
	clear
	python3 mathsfuncs.py

clean: 
	rm -rf __pycache__
	rm -f *.pyc

partial:
	clear
	python3 partial.py

lambdas:
	clear
	python3 lambdas.py

practice:
	clear
	python3 practice.py


oop:
	clear
	python3 oop.py

oopchallenge:
	clear
	python3 oopchallenge.py


oop2:
	clear
	python3 oop2.py

oop3:
	clear
	python3 oop3.py