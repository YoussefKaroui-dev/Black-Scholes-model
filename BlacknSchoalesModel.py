# -*- coding: utf-8 -*-
"""
Created on Thu Jul 10 18:22:08 2025

@author: Youssef
"""

import math
from scipy.stats import norm
# Définir les variables
S = 45  # Prix du sous-jacent
K = 40 # Prix d'exercice (Strike)
T = 0.5 # Temps restant jusqu'à l'échéance (en années)
r = 0.1 # Taux d'intérêt sans risque
vol = 0.2  # Volatilité (σ)

#S (Prix du sous-jacent) : Valeur actuelle de l'actif financier (ex : action, indice).

#K (Prix d'exercice) : Prix auquel l'option peut être exercée.

#T (Temps jusqu'à l'échéance) : Exprimé en années (ex : 0.5 pour 6 mois).

#r (Taux sans risque) : Taux annuel (ex : 0.05 pour 5%).

#vol (Volatilité) : Écart-type des rendements du sous-jacent (noté σ en mathématiques).

d1 = (math.log(S / K) + (r + 0.5 * vol**2) * T) / (vol * math.sqrt(T))
#Composante Ln(S/K) mesure le rapport entre le prix du suscajent et le strike 
#si S>K on the moeney ln positive
""" 
rT ajustement pour le taux sans risque valaeur temps de l'argent 
r le taux sans rsque
r
T
rT actualise l'impact du coût d'opportunité de ne pas investir K aujourd'hui au lieu de le payer à l'échéance t
"""
# VOL*SQRT(T) Standardise la variable en tenant compte de la volatilité et du temps.

d2= d1 - vol*math.sqrt(T)

C = S*norm.cdf(d1) - K*math.exp(-r*T)*norm.cdf(d2)

P=  K*math.exp(-r*T)*norm.cdf(-d2)-S*norm.cdf(-d1)

print('The value of d1 is: ', round(d1, 4))
print('The value of d2 is: ', round(d2, 4))
print('The price of the call option is: $', round(C, 2))
print('The price of the put option is: $', round(P, 2))