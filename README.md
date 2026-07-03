#	Black-Scholes	Options	Pricer
A	small	Python	tool	that	prices	European	call	and	put	options	using	the
Black-Scholes	formula,	computes	the	option's	delta,	and	validates	the
results	with	automated	tests.
##	What	it	does-	Prices	European	calls	and	puts	(closed-form	Black-Scholes)-	Computes	delta	(price	sensitivity	to	the	underlying)-	Verified	with	pytest:	known-value	check,	put-call	parity,	delta	check
##	Run	it
```
pip	install	numpy	scipy	pytest
python	pricer.py
pytest
```
##	Assumptions
European	exercise,	constant	volatility	and	interest	rate,	no	dividends.
##	Next	steps
Add	the	other	Greeks,	a	Monte	Carlo	pricer,	and	implied	volatility.