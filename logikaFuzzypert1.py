import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl

# Menyiapkan himpunan Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# Suhu
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 10, 20])
suhu['Normal'] = fuzz.trimf(suhu.universe, [15, 22.5, 30])
suhu['Panas'] = fuzz.trimf(suhu.universe, [25, 35, 40])

# Kelembapan
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 25, 50])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Lembab'] = fuzz.trimf(kelembapan.universe, [60, 80, 100])

# Kecepatan kipas
kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0, 20, 40])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['Cepat'] = fuzz.trimf(kecepatan.universe, [60, 80, 100])

# Aturan fuzzy
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Lembab'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Normal'] & kelembapan['Normal'], kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Lembab'], kecepatan['Cepat'])

# Membuat sistem kontrol
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# Pengujian 1
system.input['suhu'] = 15
system.input['kelembapan'] = 80
system.compute()
print(system.output['kecepatan'])
kecepatan.view(sim=system)

# Pengujian 2
system.input['suhu'] = 22
system.input['kelembapan'] = 50
system.compute()
print(system.output['kecepatan'])
kecepatan.view(sim=system)

# Pengujian 3
system.input['suhu'] = 35
system.input['kelembapan'] = 70
system.compute()
print(system.output['kecepatan'])
kecepatan.view(sim=system)