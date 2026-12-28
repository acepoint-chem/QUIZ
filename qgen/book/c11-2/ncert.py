import sys; sys.path.insert(0,'/home/claude/quiz/qgen/book/lib')
from common import *
b=Bank('c11-2','ncert')
SP,MO,EM,BO,DU,QN,EC=range(7)
S=dict(g='solved')
HC='\nUse h = 6.626 × 10^-34 J s and c = 3.00 × 10^8 m s^-1.'
H='\nUse h = 6.626 × 10^-34 J s.'

# ---------- Solved examples ----------
b.W('2.1',SP,'easy',2,'How many protons, neutrons and electrons are there in one neutral bromine atom of mass number 80? The atomic number of bromine is 35.',
'''Atomic number Z = 35 and mass number A = 80.
Number of protons = Z = 35
The atom is neutral, so number of electrons = number of protons = 35
Number of neutrons = A – Z = 80 – 35 = 45''',
['number of protons = Z = 35 / 35 protons / protons 35','number of electrons = number of protons = 35 / 35 electrons / electrons 35','80 – 35 = 45 / 45 neutrons / neutrons 45'],
'Z gives the protons. A – Z gives the neutrons. Electrons equal protons only when the species is neutral.',**S)

b.W('2.2',SP,'easy',2,'A species has 18 electrons, 16 protons and 16 neutrons. Work out its full symbol, with mass number, atomic number and charge.',
'''Atomic number = number of protons = 16, so the element is sulphur (S).
Mass number = protons + neutrons = 16 + 16 = 32
Electrons (18) are more than protons (16), so the species is an anion.
Charge = 16 – 18 = –2
This is the sulphide ion, S^2-. Full symbol: ³²₁₆S^2-
(32 is written at the top left and 16 at the bottom left of S.)''',
['sulphur / sulfur','16 + 16 = 32 / mass number 32','anion / negative ion / charge –2','S^2- / sulphide ion / sulfide ion'],
'The protons decide the element, not the electrons. 18 electrons does not mean argon here.',**S)

b.W('2.3',EM,'easy',2,'A radio station in Delhi sends out its programmes at a frequency of 1368 kHz. Find the wavelength of these waves. To which part of the electromagnetic spectrum do they belong? (c = 3.00 × 10^8 m s^-1)',
'''Frequency ν = 1368 kHz = 1368 × 10^3 s^-1
Wavelength λ = c ÷ ν
λ = (3.00 × 10^8 m s^-1) ÷ (1368 × 10^3 s^-1)
λ = 219.3 m
A wavelength of this size belongs to the radio wave region.''',
['λ = c ÷ ν / wavelength = speed ÷ frequency','219.3 m / 219 m','radio wave / radiowave / radio'],
'Change kHz to Hz (s^-1) before you divide. 1 kHz = 10^3 Hz.',**S)

b.W('2.4',EM,'easy',2,'Visible light runs from violet (400 nm) to red (750 nm). Find the frequencies, in Hz, of these two ends. (1 nm = 10^-9 m, c = 3.00 × 10^8 m s^-1)',
'''Frequency ν = c ÷ λ
Violet: ν = (3.00 × 10^8 m s^-1) ÷ (400 × 10^-9 m) = 7.50 × 10^14 Hz
Red: ν = (3.00 × 10^8 m s^-1) ÷ (750 × 10^-9 m) = 4.00 × 10^14 Hz
So visible light covers about 4.0 × 10^14 Hz to 7.5 × 10^14 Hz.''',
['ν = c ÷ λ / frequency = speed ÷ wavelength','7.50 × 10^14 Hz / 7.5 × 10^14','4.00 × 10^14 Hz / 4.0 × 10^14 / 4 × 10^14'],
'Frequency and wavelength are inversely related, so violet light has the shorter wavelength but the higher frequency.',**S)

b.W('2.5',EM,'easy',3,'A yellow radiation has a wavelength of 5800 Å. Find its (a) wavenumber and (b) frequency. (1 Å = 10^-10 m, c = 3.00 × 10^8 m s^-1)',
'''λ = 5800 Å = 5800 × 10^-10 m = 5.800 × 10^-7 m
(a) Wavenumber = 1 ÷ λ = 1 ÷ (5.800 × 10^-7 m)
= 1.724 × 10^6 m^-1 = 1.724 × 10^4 cm^-1
(b) Frequency ν = c ÷ λ = (3.00 × 10^8 m s^-1) ÷ (5.800 × 10^-7 m)
= 5.172 × 10^14 s^-1''',
['wavenumber = 1 ÷ λ / 1 ÷ λ / reciprocal of wavelength','1.724 × 10^6 m^-1 / 1.72 × 10^6 / 1.724 × 10^4 cm^-1 / 1.72 × 10^4','5.172 × 10^14 / 5.17 × 10^14'],
'Wavenumber is the number of waves in unit length. 1 m^-1 = 10^-2 cm^-1, so the value in cm^-1 is 100 times smaller.',**S)

b.W('2.6',EM,'easy',2,'Find the energy of one mole of photons if the frequency of the radiation is 5 × 10^14 Hz. (h = 6.626 × 10^-34 J s, N_A = 6.022 × 10^23 mol^-1)',
'''Energy of one photon: E = hν
E = (6.626 × 10^-34 J s) × (5 × 10^14 s^-1) = 3.313 × 10^-19 J
Energy of one mole of photons = E × N_A
= (3.313 × 10^-19 J) × (6.022 × 10^23 mol^-1)
= 1.995 × 10^5 J mol^-1 = 199.5 kJ mol^-1''',
['E = hν / energy = h × frequency','3.313 × 10^-19 J / 3.31 × 10^-19','199.5 kJ mol^-1 / 199.51 kJ mol^-1 / 200 kJ mol^-1 / 1.995 × 10^5 J mol^-1'],
'E = hν is for one photon only. Multiply by the Avogadro constant to get the energy of a mole.',**S)

b.W('2.7',EM,'medium',3,'A bulb of power 100 watt gives out light of a single wavelength, 400 nm. How many photons leave the bulb each second?'+HC,
'''Power = 100 watt = 100 J s^-1, so 100 J of light energy is given out each second.
Energy of one photon: E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (400 × 10^-9 m)
E = 4.969 × 10^-19 J
Photons per second = energy per second ÷ energy of one photon
= (100 J s^-1) ÷ (4.969 × 10^-19 J)
= 2.012 × 10^20 s^-1''',
['100 J s^-1 / 100 J of light energy','E = hc ÷ λ','4.969 × 10^-19 J / 4.97 × 10^-19','2.012 × 10^20 / 2.01 × 10^20'],
'1 watt = 1 J s^-1. Divide the total energy by the energy of one photon to count the photons.',**S)

b.W('2.8',EM,'hard',5,'Light of wavelength 300 nm falls on sodium metal. The electrons that come out have a kinetic energy of 1.68 × 10^5 J mol^-1. (a) What is the least energy needed to remove one electron from sodium? (b) What is the longest wavelength that can remove an electron?\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, N_A = 6.022 × 10^23 mol^-1.',
'''Energy of one photon: E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (300 × 10^-9 m) = 6.626 × 10^-19 J
Energy of one mole of photons = 6.626 × 10^-19 J × 6.022 × 10^23 mol^-1 = 3.99 × 10^5 J mol^-1
(a) Energy to remove electrons = photon energy – kinetic energy
= (3.99 – 1.68) × 10^5 J mol^-1 = 2.31 × 10^5 J mol^-1
For one electron = (2.31 × 10^5) ÷ (6.022 × 10^23) = 3.84 × 10^-19 J
(b) The longest wavelength has just this much energy per photon.
λ = hc ÷ E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (3.84 × 10^-19 J)
λ = 5.18 × 10^-7 m = 518 nm (green light)''',
['6.626 × 10^-19 J / 6.63 × 10^-19','3.99 × 10^5 J mol^-1','2.31 × 10^5 J mol^-1','3.84 × 10^-19 J','518 nm / 517 nm / 5.18 × 10^-7 m / 5.17 × 10^-7 m'],
'Photon energy = work function + kinetic energy. The working gives 517.7 nm, so 518 nm is the rounded value; 517 nm is also accepted.',**S)

b.W('2.9',EM,'easy',2,'A metal has a threshold frequency (ν₀) of 7.0 × 10^14 s^-1. Radiation of frequency 1.0 × 10^15 s^-1 strikes it. Find the kinetic energy of an emitted electron.'+H,
'''Einstein's equation: kinetic energy = hν – hν₀ = h(ν – ν₀)
ν – ν₀ = (10.0 × 10^14 – 7.0 × 10^14) s^-1 = 3.0 × 10^14 s^-1
Kinetic energy = (6.626 × 10^-34 J s) × (3.0 × 10^14 s^-1)
= 1.988 × 10^-19 J (about 2.0 × 10^-19 J)''',
['h(ν – ν₀) / hν – hν₀ / photon energy – work function','3.0 × 10^14','1.988 × 10^-19 J / 1.99 × 10^-19 / 2.0 × 10^-19'],
'Write both frequencies with the same power of ten before you subtract.',**S)

b.W('2.10',BO,'medium',4,'The electron in a hydrogen atom falls from n = 5 to n = 2. Find the frequency and the wavelength of the photon that is given out.\nUse E_n = –2.18 × 10^-18 ÷ n^2 J, h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1.',
'''Here the first level n_i = 5 and the final level n_f = 2.
ΔE = 2.18 × 10^-18 J × (1 ÷ n_i^2 – 1 ÷ n_f^2)
ΔE = 2.18 × 10^-18 J × (1/25 – 1/4) = –4.58 × 10^-19 J
The negative sign shows that energy is given out. The photon has energy 4.58 × 10^-19 J.
Frequency ν = ΔE ÷ h = (4.58 × 10^-19 J) ÷ (6.626 × 10^-34 J s) = 6.91 × 10^14 Hz
Wavelength λ = c ÷ ν = (3.00 × 10^8 m s^-1) ÷ (6.91 × 10^14 s^-1)
λ = 4.34 × 10^-7 m = 434 nm''',
['4.58 × 10^-19 J','ν = ΔE ÷ h / frequency = energy ÷ h','6.91 × 10^14','434 nm / 4.34 × 10^-7 m'],
'A jump that ends at n = 2 belongs to the Balmer series, so this line is in the visible region. Use the size of ΔE, without the sign, to find the frequency.',**S)

b.W('2.11',BO,'medium',3,'For the He^+ ion, find (a) the energy of the first orbit and (b) the radius of this orbit.\nFor hydrogen, the first orbit has energy –2.18 × 10^-18 J and radius 0.0529 nm.',
'''For a one-electron species with nuclear charge Z:
E_n = –2.18 × 10^-18 J × (Z^2 ÷ n^2) and r_n = 0.0529 nm × (n^2 ÷ Z)
For He^+, Z = 2 and n = 1.
(a) E_1 = –2.18 × 10^-18 J × (4 ÷ 1) = –8.72 × 10^-18 J
(b) r_1 = 0.0529 nm × (1 ÷ 2) = 0.02645 nm''',
['Z^2 ÷ n^2 / Z squared','n^2 ÷ Z','–8.72 × 10^-18 J','0.02645 nm / 0.0265 nm / 26.45 pm'],
'Energy depends on Z^2 but radius depends on 1 ÷ Z. A bigger nuclear charge holds the electron closer and more strongly.',**S)

b.W('2.12',DU,'easy',2,'A ball of mass 0.1 kg moves at 10 m s^-1. Find the wavelength of the matter wave linked with it.'+H,
'''de Broglie equation: λ = h ÷ mv
λ = (6.626 × 10^-34 J s) ÷ (0.1 kg × 10 m s^-1)
1 J = 1 kg m^2 s^-2, so the unit becomes m.
λ = 6.626 × 10^-34 m''',
['λ = h ÷ mv / h ÷ p','6.626 × 10^-34 m / 6.63 × 10^-34 m'],
'This wavelength is far too small to measure. That is why we never notice the wave nature of everyday objects.',**S)

b.W('2.13',DU,'medium',3,'An electron (mass 9.1 × 10^-31 kg) has a kinetic energy of 3.0 × 10^-25 J. Work out its velocity first, and then its de Broglie wavelength in nm.'+H,
'''Kinetic energy K = ½mv^2, so v = √(2K ÷ m)
v = √[(2 × 3.0 × 10^-25 J) ÷ (9.1 × 10^-31 kg)] = 812 m s^-1
λ = h ÷ mv
λ = (6.626 × 10^-34 J s) ÷ (9.1 × 10^-31 kg × 812 m s^-1)
λ = 8.967 × 10^-7 m = 896.7 nm''',
['v = √(2K ÷ m) / ½mv^2','812 m s^-1 / 812','λ = h ÷ mv','896.7 nm / 897 nm / 8.967 × 10^-7 m'],
'You can also go in one step with λ = h ÷ √(2mK). Do not forget the square root.',**S)

b.W('2.14',DU,'medium',2,'A photon has a wavelength of 3.6 Å. Use the de Broglie equation to find the mass that is equivalent to this moving photon.'+HC,
'''λ = 3.6 Å = 3.6 × 10^-10 m. A photon moves with the speed of light c.
From λ = h ÷ mc, m = h ÷ λc
m = (6.626 × 10^-34 J s) ÷ (3.6 × 10^-10 m × 3.00 × 10^8 m s^-1)
m = (6.626 × 10^-34) ÷ (0.108) kg
m = 6.135 × 10^-33 kg''',
['m = h ÷ λc / λ = h ÷ mc','3.6 × 10^-10 m','6.135 × 10^-33 kg / 6.14 × 10^-33 / 6.1 × 10^-33'],
'Check the power of ten: some printed solutions show 10^-29 kg, which is a misprint. This is the mass equivalent of a moving photon; a photon has no rest mass.',**S)

b.W('2.15',DU,'medium',3,'A special microscope finds the position of an electron in an atom to within 0.1 Å. What is the least uncertainty in the velocity of the electron?\nUse h = 6.626 × 10^-34 J s, mass of electron = 9.11 × 10^-31 kg, π = 3.14.',
'''Heisenberg's principle: Δx × mΔv ≥ h ÷ 4π
So the least value is Δv = h ÷ (4πmΔx)
Δx = 0.1 Å = 0.1 × 10^-10 m = 1 × 10^-11 m
Δv = (6.626 × 10^-34 J s) ÷ (4 × 3.14 × 9.11 × 10^-31 kg × 1 × 10^-11 m)
Δv = 5.79 × 10^6 m s^-1''',
['h ÷ 4π','Δv = h ÷ (4πmΔx)','5.79 × 10^6 / 5.8 × 10^6'],
'The uncertainty is as large as the usual speed of an electron in an atom, so a fixed path for the electron has no meaning.',**S)

b.W('2.16',DU,'medium',3,'A golf ball of mass 40 g moves at 45 m s^-1. Its speed is known to within 2%. Find the least uncertainty in its position. What does the answer tell you about large objects?\nUse h = 6.626 × 10^-34 J s, π = 3.14.',
'''Uncertainty in speed: Δv = 45 × (2 ÷ 100) = 0.9 m s^-1
Mass m = 40 g = 40 × 10^-3 kg
Δx = h ÷ (4πmΔv)
Δx = (6.626 × 10^-34 J s) ÷ (4 × 3.14 × 40 × 10^-3 kg × 0.9 m s^-1)
Δx = 1.47 × 10^-33 m
This is about 10^18 times smaller than the diameter of a nucleus. So for large objects the uncertainty principle puts no real limit on measurement.''',
['0.9 m s^-1','Δx = h ÷ (4πmΔv)','1.47 × 10^-33 m / 1.46 × 10^-33 / 1.5 × 10^-33','no real limit / negligible / too small to matter / no effect'],
'The mass is in the bottom of the formula. A large mass makes the uncertainty too small to matter.',**S)

b.W('2.17',QN,'easy',2,'How many orbitals in total belong to the shell with principal quantum number n = 3? Show how you get the number.',
'''For n = 3, l can be 0, 1 and 2.
l = 0 (3s): m_l = 0, so 1 orbital
l = 1 (3p): m_l = –1, 0, +1, so 3 orbitals
l = 2 (3d): m_l = –2, –1, 0, +1, +2, so 5 orbitals
Total = 1 + 3 + 5 = 9 orbitals
Check: number of orbitals = n^2 = 3^2 = 9''',
['l can be 0, 1 and 2 / l = 0, 1, 2','1 + 3 + 5 / 3s, 3p and 3d / n^2','9 orbitals / nine orbitals / total 9 / = 9'],
'A subshell has (2l + 1) orbitals and a shell has n^2 orbitals. The number of electrons would be 2n^2 = 18.',**S)

b.W('2.18',QN,'easy',2,'Give the s, p, d, f name of the orbital for each set of quantum numbers.\n(a) n = 2, l = 1\n(b) n = 4, l = 0\n(c) n = 5, l = 3\n(d) n = 3, l = 2',
'''The value of l gives the letter: l = 0 is s, 1 is p, 2 is d and 3 is f. The value of n is written before the letter.
(a) n = 2, l = 1: 2p
(b) n = 4, l = 0: 4s
(c) n = 5, l = 3: 5f
(d) n = 3, l = 2: 3d''',
['2p','4s','5f','3d'],
'The number comes from n and the letter comes from l. Remember the order s, p, d, f for l = 0, 1, 2, 3.',**S)

# ---------- Exercises 2.1-2.21 ----------
b.W('2.1',SP,'easy',3,'(i) How many electrons together have a mass of 1 g?\n(ii) Find the mass and the charge of one mole of electrons.\nMass of one electron = 9.109 × 10^-31 kg, charge = 1.602 × 10^-19 C (size only), N_A = 6.022 × 10^23 mol^-1.',
'''(i) 1 g = 1 × 10^-3 kg
Number of electrons = (1 × 10^-3 kg) ÷ (9.109 × 10^-31 kg) = 1.098 × 10^27
(ii) Mass of one mole of electrons = 9.109 × 10^-31 kg × 6.022 × 10^23 mol^-1
= 5.485 × 10^-7 kg mol^-1
Charge on one mole of electrons = 1.602 × 10^-19 C × 6.022 × 10^23 mol^-1
= 9.65 × 10^4 C mol^-1 (the charge is negative)''',
['1.098 × 10^27 / 1.099 × 10^27 / 1.10 × 10^27 / 1.1 × 10^27','5.485 × 10^-7 kg / 5.48 × 10^-7 / 5.49 × 10^-7','9.65 × 10^4 C / 96500 C / 96472 C / 96487 C'],
'Change 1 g to kg before you divide. The charge on one mole of electrons is the Faraday constant, about 96500 C. If the electron mass is rounded to 9.1 × 10^-31 kg, part (i) gives 1.099 × 10^27.')

b.W('2.2',SP,'hard',5,'(i) How many electrons are there in one mole of methane, CH4?\n(ii) For 7 mg of ^14C, find (a) the number of neutrons and (b) their total mass. Mass of a neutron = 1.675 × 10^-27 kg.\n(iii) For 34 mg of NH3 at STP, find (a) the number of protons and (b) their total mass. Mass of a proton = 1.6726 × 10^-27 kg.\nWill the answer to (iii) change if the temperature and pressure change?\nUse N_A = 6.022 × 10^23 mol^-1.',
'''(i) One CH4 molecule has 6 + 4 × 1 = 10 electrons.
Electrons in 1 mol = 10 × 6.022 × 10^23 = 6.022 × 10^24
(ii) One ^14C atom has 14 – 6 = 8 neutrons.
Moles of ^14C = (7 × 10^-3 g) ÷ (14 g mol^-1) = 5 × 10^-4 mol
(a) Neutrons = 5 × 10^-4 × 6.022 × 10^23 × 8 = 2.409 × 10^21
(b) Mass = 2.409 × 10^21 × 1.675 × 10^-27 kg = 4.035 × 10^-6 kg
(iii) One NH3 molecule has 7 + 3 × 1 = 10 protons.
Moles of NH3 = (34 × 10^-3 g) ÷ (17 g mol^-1) = 2 × 10^-3 mol
(a) Protons = 2 × 10^-3 × 6.022 × 10^23 × 10 = 1.204 × 10^22
(b) Mass = 1.204 × 10^22 × 1.6726 × 10^-27 kg = 2.015 × 10^-5 kg
No, the answer does not change. The mass of gas is fixed, so the number of protons is fixed at any temperature and pressure.''',
['6.022 × 10^24 / 6.02 × 10^24','2.409 × 10^21 / 2.4088 × 10^21 / 2.41 × 10^21','4.035 × 10^-6 kg / 4.0347 × 10^-6 / 4.03 × 10^-6 / 4.04 × 10^-6','1.204 × 10^22 / 1.2044 × 10^22 / 1.20 × 10^22','2.015 × 10^-5 kg / 2.01 × 10^-5 / 2.02 × 10^-5','does not change / no change / will not change'],
'Go mass → moles → molecules or atoms → particles. Temperature and pressure change the volume of a gas, not the number of molecules in a given mass.')

b.W('2.3',SP,'easy',3,'Find the number of protons and neutrons in each nucleus.\n(a) ^13C, Z = 6\n(b) ^16O, Z = 8\n(c) ^24Mg, Z = 12\n(d) ^56Fe, Z = 26\n(e) ^88Sr, Z = 38',
'''Protons = Z and neutrons = A – Z, where A is the mass number.
(a) ^13C: 6 protons, 13 – 6 = 7 neutrons
(b) ^16O: 8 protons, 16 – 8 = 8 neutrons
(c) ^24Mg: 12 protons, 24 – 12 = 12 neutrons
(d) ^56Fe: 26 protons, 56 – 26 = 30 neutrons
(e) ^88Sr: 38 protons, 88 – 38 = 50 neutrons''',
['A – Z','7 neutrons / 13 – 6 = 7','8 neutrons / 16 – 8 = 8','12 neutrons / 24 – 12 = 12','30 neutrons / 56 – 26 = 30','50 neutrons / 88 – 38 = 50'],
'The mass number counts protons and neutrons together, so subtract Z to get the neutrons. Heavier stable nuclei have more neutrons than protons.')

b.W('2.4',SP,'easy',2,'Write the full symbol, with mass number (A) and atomic number (Z), for each atom.\n(i) Z = 17, A = 35\n(ii) Z = 92, A = 233\n(iii) Z = 4, A = 9',
'''A is written at the top left and Z at the bottom left of the element symbol.
(i) Z = 17 is chlorine: ³⁵₁₇Cl
(ii) Z = 92 is uranium: ²³³₉₂U
(iii) Z = 4 is beryllium: ⁹₄Be''',
['chlorine / Cl','uranium / U','beryllium / Be'],
'Z tells you which element it is. A tells you which isotope of that element it is.')

b.W('2.5',EM,'easy',3,'A sodium lamp gives yellow light of wavelength 580 nm. Find the frequency and the wavenumber of this light. (c = 3.00 × 10^8 m s^-1)',
'''λ = 580 nm = 580 × 10^-9 m
Frequency ν = c ÷ λ = (3.00 × 10^8 m s^-1) ÷ (580 × 10^-9 m)
ν = 5.17 × 10^14 s^-1
Wavenumber = 1 ÷ λ = 1 ÷ (580 × 10^-9 m)
= 1.72 × 10^6 m^-1''',
['ν = c ÷ λ','5.17 × 10^14','1.72 × 10^6 m^-1 / 1.724 × 10^6 / 1.72 × 10^4 cm^-1'],
'Frequency counts waves in one second. Wavenumber counts waves in one metre.')

b.W('2.6',EM,'easy',3,'Find the energy of one photon of light that has\n(i) a frequency of 3 × 10^15 Hz\n(ii) a wavelength of 0.50 Å.'+HC,
'''(i) E = hν = (6.626 × 10^-34 J s) × (3 × 10^15 s^-1)
E = 1.988 × 10^-18 J
(ii) λ = 0.50 Å = 0.50 × 10^-10 m
E = hc ÷ λ = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (0.50 × 10^-10 m)
E = 3.98 × 10^-15 J''',
['E = hν','1.988 × 10^-18 J / 1.99 × 10^-18','E = hc ÷ λ','3.98 × 10^-15 J / 3.976 × 10^-15'],
'A very short wavelength means a very high energy. The photon in part (ii) is an X-ray photon.')

b.W('2.7',EM,'easy',3,'A light wave has a period of 2.0 × 10^-10 s. Find its frequency, wavelength and wavenumber. (c = 3.00 × 10^8 m s^-1)',
'''The period T is the time for one wave.
Frequency ν = 1 ÷ T = 1 ÷ (2.0 × 10^-10 s) = 5.0 × 10^9 s^-1
Wavelength λ = c ÷ ν = (3.00 × 10^8 m s^-1) ÷ (5.0 × 10^9 s^-1) = 6.0 × 10^-2 m
Wavenumber = 1 ÷ λ = 1 ÷ (6.0 × 10^-2 m) = 16.7 m^-1''',
['1 ÷ T / 1 ÷ period / reciprocal of period','5.0 × 10^9 / 5 × 10^9','6.0 × 10^-2 m / 6 × 10^-2 m / 6 cm / 0.06 m','16.7 m^-1 / 16.66 m^-1 / 16.67 m^-1'],
'Period and frequency are reciprocals. Once you have the frequency, the other two values follow.')

b.W('2.8',EM,'medium',2,'Light of wavelength 4000 pm must supply 1 J of energy. How many photons are needed?'+HC,
'''λ = 4000 pm = 4000 × 10^-12 m = 4 × 10^-9 m
Energy of one photon E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (4 × 10^-9 m) = 4.97 × 10^-17 J
Number of photons = (1 J) ÷ (4.97 × 10^-17 J) = 2.012 × 10^16''',
['4 × 10^-9 m / 4000 × 10^-12 m','4.97 × 10^-17 J / 4.969 × 10^-17','2.012 × 10^16 / 2.01 × 10^16'],
'1 pm = 10^-12 m. Do not mix it up with nm (10^-9 m).')

b.W('2.9',EM,'hard',5,'A photon of wavelength 4 × 10^-7 m strikes a metal whose work function is 2.13 eV. Find\n(i) the energy of the photon in eV\n(ii) the kinetic energy of the emitted electron\n(iii) the velocity of this photoelectron.\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, 1 eV = 1.602 × 10^-19 J, mass of electron = 9.11 × 10^-31 kg.',
'''(i) E = hc ÷ λ = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (4 × 10^-7 m) = 4.97 × 10^-19 J
In eV: E = (4.97 × 10^-19) ÷ (1.602 × 10^-19) = 3.10 eV
(ii) Kinetic energy = photon energy – work function
= 3.10 – 2.13 = 0.97 eV
(iii) 0.97 eV = 0.97 × 1.602 × 10^-19 J = 1.55 × 10^-19 J
½mv^2 = 1.55 × 10^-19 J, so v = √[(2 × 1.55 × 10^-19) ÷ (9.11 × 10^-31)]
v = 5.84 × 10^5 m s^-1''',
['3.10 eV / 3.1 eV','photon energy – work function / hν – W','0.97 eV / 1.55 × 10^-19 J','½mv^2 / √(2K ÷ m)','5.84 × 10^5 / 5.85 × 10^5 / 5.83 × 10^5'],
'Subtract the energies in the same unit, and change the kinetic energy to joules before you find the velocity.')

b.W('2.10',EM,'medium',3,'Radiation of wavelength 242 nm has just enough energy to ionise a sodium atom. Find the ionisation energy of sodium in kJ mol^-1.\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, N_A = 6.022 × 10^23 mol^-1.',
'''"Just enough" means that the energy of one photon is the ionisation energy of one atom.
E = hc ÷ λ = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (242 × 10^-9 m)
E = 8.214 × 10^-19 J per atom
For one mole: E = 8.214 × 10^-19 J × 6.022 × 10^23 mol^-1
= 4.95 × 10^5 J mol^-1 = 495 kJ mol^-1''',
['E = hc ÷ λ','8.214 × 10^-19 J / 8.21 × 10^-19','495 kJ mol^-1 / 494 kJ mol^-1 / 494.6 kJ mol^-1 / 494.7 kJ mol^-1'],
'One photon ionises one atom. Multiply by the Avogadro constant and divide by 1000 to get kJ mol^-1. If you round earlier you may get 494.')

b.W('2.11',EM,'medium',3,'A 25 watt bulb gives out yellow light of a single wavelength, 0.57 µm. At what rate (per second) does it give out photons?'+HC,
'''λ = 0.57 µm = 0.57 × 10^-6 m
Energy of one photon E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (0.57 × 10^-6 m) = 3.487 × 10^-19 J
25 watt = 25 J s^-1
Photons per second = (25 J s^-1) ÷ (3.487 × 10^-19 J) = 7.17 × 10^19 s^-1''',
['3.487 × 10^-19 J / 3.49 × 10^-19 / 3.48 × 10^-19','25 J s^-1','7.17 × 10^19 / 7.18 × 10^19 / 7.2 × 10^19'],
'1 µm = 10^-6 m and 1 watt = 1 J s^-1. This takes it that all the power of the bulb comes out as light.')

b.W('2.12',EM,'medium',3,'When light of wavelength 6800 Å falls on a metal, electrons come out with zero velocity. Find the threshold frequency (ν₀) and the work function (W₀) of the metal.'+HC,
'''Zero velocity means zero kinetic energy, so this light has exactly the threshold frequency.
λ₀ = 6800 Å = 6.8 × 10^-7 m
ν₀ = c ÷ λ₀ = (3.00 × 10^8 m s^-1) ÷ (6.8 × 10^-7 m) = 4.41 × 10^14 s^-1
W₀ = hν₀ = (6.626 × 10^-34 J s) × (4.41 × 10^14 s^-1) = 2.92 × 10^-19 J''',
['zero kinetic energy / kinetic energy is zero / no kinetic energy','4.41 × 10^14','W₀ = hν₀ / work function = hν₀','2.92 × 10^-19 J / 2.91 × 10^-19 / 2.9 × 10^-19'],
'At the threshold frequency the whole photon energy is used to free the electron and nothing is left for motion.')

b.W('2.13',BO,'medium',3,'The electron in a hydrogen atom drops from n = 4 to n = 2. What is the wavelength of the light given out?\nUse E_n = –2.18 × 10^-18 ÷ n^2 J, h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1.',
'''Energy given out = 2.18 × 10^-18 J × (1/2^2 – 1/4^2)
= 2.18 × 10^-18 J × (1/4 – 1/16) = 2.18 × 10^-18 J × 0.1875
= 4.09 × 10^-19 J
λ = hc ÷ E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (4.09 × 10^-19 J)
λ = 4.86 × 10^-7 m = 486 nm''',
['0.1875 / 0.188','4.09 × 10^-19 J / 4.0875 × 10^-19 / 4.08 × 10^-19','λ = hc ÷ E','486 nm / 4.86 × 10^-7 m'],
'This is the blue-green line of the Balmer series. All jumps that end at n = 2 belong to this series.')

b.W('2.14',BO,'medium',3,'The electron of a hydrogen atom is in the n = 5 orbit. How much energy is needed to ionise the atom? Compare it with the energy needed when the electron is in the n = 1 orbit.\nUse E_n = –2.18 × 10^-18 ÷ n^2 J.',
'''Ionisation takes the electron to n = ∞, where its energy is 0.
Energy needed from level n = 0 – E_n = 2.18 × 10^-18 ÷ n^2 J
From n = 5: E = 2.18 × 10^-18 ÷ 25 = 8.72 × 10^-20 J
From n = 1: E = 2.18 × 10^-18 ÷ 1 = 2.18 × 10^-18 J
Ratio = (2.18 × 10^-18) ÷ (8.72 × 10^-20) = 25
So removing the electron from n = 1 needs 25 times more energy.''',
['n = ∞ / infinity','8.72 × 10^-20 J','2.18 × 10^-18 J','25 times / ratio = 25 / = 25'],
'The higher the orbit, the farther the electron is from the nucleus and the weaker the hold on it.')

b.W('2.15',BO,'easy',2,'Hydrogen atoms have their electrons in the n = 6 level. What is the largest number of different emission lines that can form as the electrons come down to the ground state?',
'''The electron can come down in one jump or in several steps, through any of the lower levels.
Number of lines = n(n – 1) ÷ 2
= 6 × 5 ÷ 2 = 15 lines
Check: 5 lines from n = 6, 4 from n = 5, 3 from n = 4, 2 from n = 3 and 1 from n = 2.
5 + 4 + 3 + 2 + 1 = 15''',
['n(n – 1) ÷ 2 / 5 + 4 + 3 + 2 + 1','15 lines / = 15 / fifteen'],
'All 15 lines need a large number of atoms. One single electron can give at most 5 lines, by dropping one level at a time.')

b.W('2.16',BO,'easy',3,'(i) The first orbit of the hydrogen atom has an energy of –2.18 × 10^-18 J atom^-1. What is the energy of the fifth orbit?\n(ii) Find the radius of the fifth Bohr orbit of hydrogen. The first orbit has a radius of 0.0529 nm.',
'''(i) E_n = E_1 ÷ n^2
E_5 = (–2.18 × 10^-18 J) ÷ 5^2 = –8.72 × 10^-20 J atom^-1
(ii) r_n = r_1 × n^2 for hydrogen
r_5 = 0.0529 nm × 25 = 1.3225 nm (about 1.32 nm)''',
['E_1 ÷ n^2 / ÷ n^2','–8.72 × 10^-20 J','r_1 × n^2 / × n^2 / 0.0529 nm × 25','1.3225 nm / 1.32 nm / 1.323 nm'],
'The energy of a bound electron is always negative, so keep the minus sign. The energy falls in size as 1 ÷ n^2, but the radius grows as n^2.')

b.W('2.17',BO,'medium',3,'Find the wavenumber of the Balmer line of hydrogen that has the longest wavelength. (Rydberg constant = 109677 cm^-1)',
'''Balmer series: the electron ends at n = 2.
The longest wavelength means the smallest energy gap, so the electron starts from the nearest level, n = 3.
Wavenumber = 109677 × (1/2^2 – 1/3^2) cm^-1
= 109677 × (1/4 – 1/9) = 109677 × 5/36
= 1.523 × 10^4 cm^-1 = 1.523 × 10^6 m^-1''',
['n = 3','smallest energy gap / lowest energy / smallest energy','1.523 × 10^4 cm^-1 / 1.523 × 10^6 m^-1 / 1.52 × 10^4 / 1.52 × 10^6 / 15233 cm^-1'],
'Longest wavelength = lowest energy = the jump from the very next level. The shortest wavelength of a series comes from n = ∞.')

b.W('2.18',BO,'hard',4,'(a) How much energy, in joule, is needed to take the electron of a hydrogen atom from the first Bohr orbit to the fifth?\n(b) What is the wavelength of the light given out when this electron returns to the ground state?\nThe ground state energy is –2.18 × 10^-11 erg. (1 erg = 10^-7 J, h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1)',
'''E_1 = –2.18 × 10^-11 erg = –2.18 × 10^-18 J
(a) ΔE = E_5 – E_1 = 2.18 × 10^-18 J × (1 – 1/25)
= 2.18 × 10^-18 J × 0.96 = 2.09 × 10^-18 J
(b) The same energy is given out when the electron returns to n = 1.
λ = hc ÷ ΔE = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (2.09 × 10^-18 J)
λ = 9.50 × 10^-8 m = 950 Å (95.0 nm)''',
['0.96','2.09 × 10^-18 J / 2.08 × 10^-18 / 2.093 × 10^-18','λ = hc ÷ ΔE','950 Å / 9.50 × 10^-8 m / 9.5 × 10^-8 m / 95 nm / 95.0 nm'],
'Change erg to joule first. A jump that ends at n = 1 is in the Lyman series, so the light is ultraviolet.')

b.W('2.19',BO,'medium',3,'The energy of the electron in a hydrogen atom is E_n = –2.18 × 10^-18 ÷ n^2 J. Find the energy needed to remove the electron completely from the n = 2 orbit. What is the longest wavelength of light, in cm, that can do this?'+HC,
'''Removing the electron takes it from n = 2 to n = ∞, where E = 0.
ΔE = 0 – (–2.18 × 10^-18 ÷ 4) J = 5.45 × 10^-19 J
The longest wavelength has exactly this energy per photon.
λ = hc ÷ ΔE = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (5.45 × 10^-19 J)
λ = 3.647 × 10^-7 m = 3.647 × 10^-5 cm''',
['n = ∞ / infinity','5.45 × 10^-19 J','3.647 × 10^-5 cm / 3.65 × 10^-5 cm / 3647 Å / 3.647 × 10^-7 m'],
'A longer wavelength has less energy than 5.45 × 10^-19 J per photon, so it cannot free the electron. 1 m = 100 cm.')

b.W('2.20',DU,'easy',2,'An electron moves with a velocity of 2.05 × 10^7 m s^-1. Find its de Broglie wavelength.\nUse h = 6.626 × 10^-34 J s, mass of electron = 9.11 × 10^-31 kg.',
'''λ = h ÷ mv
λ = (6.626 × 10^-34 J s) ÷ (9.11 × 10^-31 kg × 2.05 × 10^7 m s^-1)
λ = (6.626 × 10^-34) ÷ (1.868 × 10^-23) m
λ = 3.55 × 10^-11 m''',
['λ = h ÷ mv / h ÷ p','3.55 × 10^-11 m / 3.548 × 10^-11 / 35.5 pm'],
'The wavelength is close to the size of an atom, so the wave nature of an electron can be seen in experiments.')

b.W('2.21',DU,'medium',3,'The kinetic energy (K) of an electron is 3.0 × 10^-25 J and its mass is 9.1 × 10^-31 kg. Find its de Broglie wavelength in Å, using the link between momentum and kinetic energy.'+H,
'''Momentum p = mv and K = ½mv^2, so p = √(2mK)
p = √(2 × 9.1 × 10^-31 kg × 3.0 × 10^-25 J)
p = √(5.46 × 10^-55) = 7.389 × 10^-28 kg m s^-1
λ = h ÷ p = (6.626 × 10^-34 J s) ÷ (7.389 × 10^-28 kg m s^-1)
λ = 8.967 × 10^-7 m = 8967 Å''',
['p = √(2mK) / √(2mK) / v = 812 / ½mv^2','7.389 × 10^-28 / 7.39 × 10^-28','8967 Å / 8.967 × 10^-7 m / 896.7 nm / 8.97 × 10^-7 m'],
'λ = h ÷ √(2mK) saves the step of finding the velocity. If you do find it, v = 812 m s^-1.')

# ---------- Exercises 2.22-2.45 ----------
b.W('2.22',SP,'easy',2,'Species with the same number of electrons are called isoelectronic. Sort these species into isoelectronic groups: Na^+, K^+, Mg^2+, Ca^2+, S^2-, Ar.\nAtomic numbers: Na = 11, Mg = 12, S = 16, Ar = 18, K = 19, Ca = 20.',
'''Electrons = atomic number – charge (with its sign)
Na^+: 11 – 1 = 10
Mg^2+: 12 – 2 = 10
K^+: 19 – 1 = 18
Ca^2+: 20 – 2 = 18
S^2-: 16 + 2 = 18
Ar: 18
Group with 10 electrons: Na^+ and Mg^2+
Group with 18 electrons: K^+, Ca^2+, S^2- and Ar''',
['Na^+ and Mg^2+ / 10 electrons: Na^+, Mg^2+','K^+, Ca^2+, S^2- and Ar / 18 electrons','10 electrons / 10'],
'A positive ion has lost electrons and a negative ion has gained electrons. Ca^2+ has 18 electrons, so it goes with Ar and not with Na^+.')

b.W('2.23',EC,'medium',5,'(i) Write the electronic configurations of (a) H^- (b) Na^+ (c) O^2- (d) F^-.\n(ii) Give the atomic numbers of the elements whose last electrons are (a) 3s^1 (b) 2p^3 (c) 3p^5.\n(iii) Name the atoms with these configurations: (a) [He] 2s^1 (b) [Ne] 3s^2 3p^3 (c) [Ar] 4s^2 3d^1.',
'''(i) Count the electrons first, then fill the orbitals.
(a) H^- has 2 electrons: 1s^2
(b) Na^+ has 10 electrons: 1s^2 2s^2 2p^6
(c) O^2- has 10 electrons: 1s^2 2s^2 2p^6
(d) F^- has 10 electrons: 1s^2 2s^2 2p^6
(ii) Write the full configuration and add the electrons.
(a) 1s^2 2s^2 2p^6 3s^1: Z = 11 (sodium)
(b) 1s^2 2s^2 2p^3: Z = 7 (nitrogen)
(c) 1s^2 2s^2 2p^6 3s^2 3p^5: Z = 17 (chlorine)
(iii) (a) 2 + 1 = 3 electrons: lithium, Li
(b) 10 + 2 + 3 = 15 electrons: phosphorus, P
(c) 18 + 2 + 1 = 21 electrons: scandium, Sc''',
['1s^2 2s^2 2p^6','Z = 11 / 11','Z = 7 / 7','Z = 17 / 17','lithium / Li','phosphorus / P','scandium / Sc'],
'For an ion, add electrons for a negative charge and remove them for a positive charge. For a neutral atom, the number of electrons equals Z.')

b.W('2.24',QN,'easy',1,'Which is the lowest shell (value of n) that can have g orbitals? Give a reason.',
'''The letters s, p, d, f, g stand for l = 0, 1, 2, 3, 4. So a g orbital has l = 4.
In a shell, l goes from 0 to n – 1.
So n – 1 must be at least 4, which gives n = 5.
The lowest value is n = 5.''',
['l = 4','n – 1','n = 5'],
'The largest l in a shell is always n – 1. In the same way d orbitals start at n = 3 and f orbitals at n = 4.')

b.W('2.25',QN,'easy',2,'An electron is in one of the 3d orbitals. What values can n, l and m_l have for this electron?',
'''The number in 3d gives n = 3.
The letter d means l = 2.
For l = 2, m_l can be –2, –1, 0, +1 or +2. One electron has any one of these five values.''',
['n = 3','l = 2','–2, –1, 0, +1 / –2, –1, 0, 1'],
'm_l runs from –l to +l. The five values match the five d orbitals.')

b.W('2.26',EC,'easy',2,'An atom has 29 electrons and 35 neutrons. Find (i) the number of protons and (ii) the electronic configuration of the element.',
'''(i) An atom is neutral, so protons = electrons = 29.
(ii) Z = 29 is copper, Cu.
Configuration: 1s^2 2s^2 2p^6 3s^2 3p^6 3d^10 4s^1, or [Ar] 3d^10 4s^1''',
['protons = electrons = 29 / 29 protons / 29','copper / Cu','3d^10 4s^1 / 4s^1 3d^10'],
'Copper is an exception. It has 3d^10 4s^1 and not 3d^9 4s^2, because a completely filled d subshell is more stable.')

b.W('2.27',SP,'easy',2,'How many electrons are there in each species: H2^+, H2 and O2^+? (Atomic numbers: H = 1, O = 8)',
'''Add the electrons of all the atoms, then take away one for each positive charge.
H2^+: 1 + 1 – 1 = 1 electron
H2: 1 + 1 = 2 electrons
O2^+: 8 + 8 – 1 = 15 electrons''',
['1 electron / 1 + 1 – 1 = 1','2 electrons / 1 + 1 = 2','15 electrons / 8 + 8 – 1 = 15'],
'The charge belongs to the whole molecule, so remove one electron in total and not one from each atom.')

b.W('2.28',QN,'medium',4,'(i) An orbital has n = 3. What values of l and m_l are possible?\n(ii) Give the values of l and m_l for electrons in a 3d orbital.\n(iii) Which of these orbitals can exist: 1p, 2s, 2p, 3f?',
'''(i) l goes from 0 to n – 1, and m_l goes from –l to +l. For n = 3:
l = 0: m_l = 0
l = 1: m_l = –1, 0, +1
l = 2: m_l = –2, –1, 0, +1, +2
(ii) For 3d, l = 2 and m_l = –2, –1, 0, +1, +2
(iii) 2s and 2p can exist.
1p cannot exist: for n = 1, l can only be 0.
3f cannot exist: f needs l = 3, but for n = 3 the largest l is 2.''',
['l = 0: m_l = 0 / l = 0','l = 1: m_l = –1, 0, +1 / l = 1','l = 2','–2, –1, 0, +1, +2','2s and 2p can exist / 2s and 2p / 2s, 2p'],
'l can never be equal to n. This one rule removes 1p, 2d and 3f.')

b.W('2.29',QN,'easy',2,'Name the orbital for each pair of quantum numbers.\n(a) n = 1, l = 0\n(b) n = 3, l = 1\n(c) n = 4, l = 2\n(d) n = 4, l = 3',
'''l = 0, 1, 2, 3 stand for s, p, d, f. Write n first and then the letter.
(a) 1s
(b) 3p
(c) 4d
(d) 4f''',
['1s','3p','4d','4f'],
'n tells you the shell and l tells you the subshell. m_l is not needed to name the subshell.')

b.W('2.30',QN,'medium',4,'Which of these sets of quantum numbers are not possible? Give the reason for each one.\n(a) n = 0, l = 0, m_l = 0, m_s = +½\n(b) n = 1, l = 0, m_l = 0, m_s = –½\n(c) n = 1, l = 1, m_l = 0, m_s = +½\n(d) n = 2, l = 1, m_l = 0, m_s = –½\n(e) n = 3, l = 3, m_l = –3, m_s = +½\n(f) n = 3, l = 1, m_l = 0, m_s = +½',
'''Rules: n = 1, 2, 3 …; l = 0 to n – 1; m_l = –l to +l; m_s = +½ or –½.
Sets (a), (c) and (e) are not possible.
(a) n cannot be zero. The lowest value of n is 1.
(c) For n = 1, l can only be 0, so l = 1 is not allowed.
(e) For n = 3, l can be 0, 1 or 2 only, so l = 3 is not allowed.
Sets (b), (d) and (f) follow all the rules. They describe electrons in 1s, 2p and 3p orbitals.''',
['(a), (c) and (e) / a, c, e','n cannot be zero / lowest value of n is 1 / n starts from 1','l can only be 0 / l = 1 is not allowed / l cannot be 1','l = 3 is not allowed / 0, 1 or 2 only / l cannot be 3'],
'Check the numbers in order: n first, then l against n, then m_l against l. In sets (c) and (e) l equals n, which is never allowed.')

b.W('2.31',QN,'medium',2,'What is the largest number of electrons in an atom that can have these quantum numbers?\n(a) n = 4, m_s = –½\n(b) n = 3, l = 0',
'''(a) For n = 4, number of orbitals = n^2 = 16. A full shell has 2n^2 = 32 electrons.
Each orbital holds only one electron with m_s = –½.
So 16 electrons can have n = 4 and m_s = –½.
(b) n = 3, l = 0 is the 3s orbital. One orbital holds 2 electrons.
So the answer is 2 electrons.''',
['16 electrons','n^2 = 16 / 2n^2 = 32 / half of 32','3s','2 electrons'],
'Half of the electrons in a full shell have m_s = +½ and half have m_s = –½.')

b.W('2.32',DU,'medium',3,'Show that the circumference of a Bohr orbit of hydrogen is a whole number multiple of the de Broglie wavelength of the electron moving in it.',
'''Bohr's condition for angular momentum: mvr = nh ÷ 2π, where n = 1, 2, 3 …
Rearrange: 2πr = n × (h ÷ mv)     … (1)
de Broglie equation for the electron: λ = h ÷ mv     … (2)
Put (2) into (1): 2πr = nλ
2πr is the circumference of the orbit and n is a whole number. So the circumference is a whole number multiple of the wavelength.''',
['mvr = nh ÷ 2π','λ = h ÷ mv','2πr = nλ'],
'The electron wave must fit exactly around the orbit. In the nth orbit there are n full waves.')

b.W('2.33',BO,'medium',3,'In the spectrum of He^+, the electron jumps from n = 4 to n = 2. Which jump in the hydrogen atom gives light of the same wavelength?',
'''For a one-electron species: 1/λ = RZ^2 × (1/n_1^2 – 1/n_2^2), where R is the Rydberg constant.
For He^+, Z = 2: 1/λ = R × 4 × (1/2^2 – 1/4^2) = R × 4 × 3/16 = 3R/4
For hydrogen, Z = 1: R × (1/n_1^2 – 1/n_2^2) = 3R/4
So 1/n_1^2 – 1/n_2^2 = 3/4 = 1/1^2 – 1/2^2
n_1 = 1 and n_2 = 2
The jump is from n = 2 to n = 1 in hydrogen.''',
['Z^2 / Z squared / Z = 2','n_1 = 1 and n_2 = 2 / 0.75','n = 2 to n = 1 / 2 to 1 / n = 2 → n = 1'],
'For the same wavelength, divide each level number of the He^+ jump by Z = 2: 4 becomes 2 and 2 becomes 1.')

b.W('2.34',BO,'easy',2,'Find the energy needed for this change:\nHe^+(g) → He^2+(g) + e^-\nThe ionisation energy of a hydrogen atom in its ground state is 2.18 × 10^-18 J atom^-1.',
'''He^+ has only one electron, so E_n = –2.18 × 10^-18 × (Z^2 ÷ n^2) J.
For He^+, Z = 2 and n = 1:
E_1 = –2.18 × 10^-18 × 4 = –8.72 × 10^-18 J
Energy needed = 0 – E_1 = 8.72 × 10^-18 J per ion''',
['Z^2 / Z = 2 / × 4','8.72 × 10^-18 J'],
'For one-electron species the ionisation energy grows as Z^2, so He^+ needs 4 times the energy that H needs.')

b.W('2.35',MO,'easy',2,'A carbon atom has a diameter of 0.15 nm. How many carbon atoms can sit side by side in a straight line along a 20 cm scale?',
'''Length of the scale = 20 cm = 0.20 m
Diameter of one atom = 0.15 nm = 1.5 × 10^-10 m
Number of atoms = length ÷ diameter
= (0.20 m) ÷ (1.5 × 10^-10 m) = 1.33 × 10^9''',
['1.5 × 10^-10 m / 0.15 × 10^-9 m','length ÷ diameter','1.33 × 10^9 / 1.3 × 10^9'],
'Each atom takes up one diameter of the line, not one radius. Put both lengths in the same unit.')

b.W('2.36',MO,'easy',2,'2 × 10^8 carbon atoms are placed side by side in a line. The line is 2.4 cm long. Find the radius of a carbon atom in nm.',
'''Diameter of one atom = length ÷ number of atoms
= (2.4 × 10^-2 m) ÷ (2 × 10^8) = 1.2 × 10^-10 m = 0.12 nm
Radius = diameter ÷ 2 = 0.12 nm ÷ 2 = 0.06 nm''',
['1.2 × 10^-10 m / 0.12 nm','diameter ÷ 2','0.06 nm / 0.060 nm / 6 × 10^-11 m / 60 pm'],
'The division gives the diameter. Do not forget to divide by 2 for the radius.')

b.W('2.37',MO,'easy',3,'A zinc atom has a diameter of 2.6 Å.\n(a) Find its radius in pm.\n(b) How many zinc atoms, placed side by side, make a line 1.6 cm long?',
'''(a) Radius = 2.6 Å ÷ 2 = 1.3 Å
1 Å = 100 pm, so radius = 130 pm = 1.3 × 10^2 pm
(b) Diameter = 2.6 × 10^-10 m and length = 1.6 × 10^-2 m
Number of atoms = (1.6 × 10^-2 m) ÷ (2.6 × 10^-10 m) = 6.15 × 10^7''',
['130 pm / 1.3 × 10^2 pm','1.6 × 10^-2 m / 2.6 × 10^-10 m','6.15 × 10^7 / 6.154 × 10^7 / 6.2 × 10^7'],
'1 Å = 100 pm = 10^-10 m. The answer to (b) is a plain number, so it has no unit.')

b.W('2.38',SP,'easy',2,'A particle carries a static charge of size 2.5 × 10^-16 C because of extra electrons on it. How many extra electrons does it have? (Charge on one electron = 1.602 × 10^-19 C in size)',
'''Total charge = number of electrons × charge on one electron
n = q ÷ e
n = (2.5 × 10^-16 C) ÷ (1.602 × 10^-19 C)
n = 1560 electrons (about 1.6 × 10^3)''',
['q ÷ e / total charge ÷ charge on one electron','1560 / 1561 / 1562 / 1563 / 1.56 × 10^3'],
'Charge is quantised: any charge is a whole number multiple of the charge on one electron.')

b.W('2.39',SP,'easy',2,'In the oil drop experiment of Millikan, the drops get charged with the help of X-rays. One drop has a charge of –1.282 × 10^-18 C. How many extra electrons are on it? (Charge on one electron = –1.602 × 10^-19 C)',
'''n = charge on the drop ÷ charge on one electron
n = (–1.282 × 10^-18 C) ÷ (–1.602 × 10^-19 C)
n = 8.00
So the drop has 8 extra electrons.''',
['charge on the drop ÷ charge on one electron / q ÷ e','8 extra electrons / 8 electrons / n = 8 / 8.00'],
'Millikan saw that the charge on every drop was a whole number multiple of 1.6 × 10^-19 C. That number is the charge on one electron.')

b.W('2.40',MO,'medium',3,'In the experiment of Rutherford, α-particles were shot at a thin foil of a heavy metal such as gold or platinum. What would change if a foil of a light metal such as aluminium were used? Explain.',
'''An aluminium nucleus has a much smaller positive charge (Z = 13) than a gold nucleus (Z = 79). It is also lighter and smaller.
So it repels the positive α-particles less strongly.
More α-particles would go straight through the foil.
Fewer α-particles would be deflected, and the angles of deflection would be smaller.
Very few or almost none would bounce back.''',
['smaller positive charge / less positive charge / lower nuclear charge / fewer protons','repels / repulsion / less strongly','more α-particles would go straight through / more pass straight / more undeflected','fewer α-particles would be deflected / fewer deflected / less deflection'],
'Deflection comes from the repulsion between the nucleus and the α-particle. A larger nuclear charge gives larger and more frequent deflections.')

b.W('2.41',SP,'medium',2,'Bromine can be shown as ⁷⁹₃₅Br or as ⁷⁹Br. But ³⁵₇₉Br and ³⁵Br are not accepted. Explain why.',
'''The mass number (A) goes at the top left and the atomic number (Z) at the bottom left. For this atom A = 79 and Z = 35.
In ³⁵₇₉Br the two numbers have changed places. It would mean Z = 79 and A = 35, which is wrong. A cannot be smaller than Z.
⁷⁹Br is accepted because every bromine atom has Z = 35. The symbol Br already tells us Z, so it can be left out.
³⁵Br is not accepted because 35 at the top would be read as the mass number. The mass number must be shown correctly, since isotopes of one element have different mass numbers.''',
['mass number (A) goes at the top / mass number at top / A at the top left','atomic number (Z) at the bottom / Z at the bottom','symbol Br already tells us Z / every bromine atom has Z = 35 / atomic number is fixed for an element','isotopes'],
'Z is fixed for an element, so it may be left out. A is not fixed, so it must be written.')

b.W('2.42',SP,'medium',3,'An element has mass number 81. Its nucleus has 31.7% more neutrons than protons. Find the element and write its symbol with A and Z.',
'''Let the number of protons be p.
Neutrons = p + 0.317p = 1.317p
Mass number: p + 1.317p = 81
2.317p = 81, so p = 34.96, which is 35
Neutrons = 81 – 35 = 46
Z = 35 is bromine. Symbol: ⁸¹₃₅Br''',
['1.317p / 1.317','2.317p = 81 / p + 1.317p = 81','35','bromine / Br'],
'"31.7% more than protons" means 1.317 times the protons. The number of protons must be a whole number.')

b.W('2.43',SP,'medium',3,'An ion has mass number 37 and a charge of –1. It has 11.1% more neutrons than electrons. Find the symbol of the ion.',
'''Let the number of electrons be x.
The charge is –1, so protons = x – 1.
Neutrons = x + 0.111x = 1.111x
Mass number: (x – 1) + 1.111x = 37
2.111x = 38, so x = 18
Protons = 18 – 1 = 17, neutrons = 37 – 17 = 20
Z = 17 is chlorine. The ion is Cl^-. Full symbol: ³⁷₁₇Cl^-''',
['x – 1 / protons = electrons – 1','1.111x / 1.111','x = 18 / 18 electrons / 18','17','Cl^- / chloride'],
'The neutrons are compared with the electrons here, not with the protons. In a –1 ion there is one electron more than the protons.')

b.W('2.44',SP,'medium',3,'An ion has mass number 56 and a charge of +3. It has 30.4% more neutrons than electrons. Find the symbol of the ion.',
'''Let the number of electrons be x.
The charge is +3, so protons = x + 3.
Neutrons = x + 0.304x = 1.304x
Mass number: (x + 3) + 1.304x = 56
2.304x = 53, so x = 23
Protons = 23 + 3 = 26, neutrons = 56 – 26 = 30
Z = 26 is iron. The ion is Fe^3+. Full symbol: ⁵⁶₂₆Fe^3+''',
['x + 3 / protons = electrons + 3','1.304x / 1.304','x = 23 / 23 electrons / 23','26','Fe^3+ / iron'],
'A +3 ion has lost 3 electrons, so it has 3 more protons than electrons. Find Z from the protons, never from the electrons.')

b.W('2.45',EM,'easy',2,'Write these radiations in order of increasing frequency:\n(a) microwaves from a microwave oven\n(b) amber light from a traffic signal\n(c) radio waves from an FM station\n(d) cosmic rays from outer space\n(e) X-rays',
'''Order of the regions, from low to high frequency: radio waves, microwaves, visible light, X-rays, cosmic rays.
FM radio < microwaves < amber light < X-rays < cosmic rays
So the order is (c) < (a) < (b) < (e) < (d).''',
['FM radio < microwaves < amber light < X-rays < cosmic rays / (c) < (a) < (b) < (e) < (d) / c < a < b < e < d'],
'Read the question for the word "increasing". The order of wavelength is just the opposite of the order of frequency.')

# ---------- Exercises 2.46-2.67 ----------
b.W('2.46',EM,'medium',3,'A nitrogen laser gives radiation of wavelength 337.1 nm. It sends out 5.6 × 10^24 photons in one second. Find the energy given out in this second and the power of the laser.'+HC,
'''Energy of one photon E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (337.1 × 10^-9 m) = 5.897 × 10^-19 J
Total energy = 5.6 × 10^24 × 5.897 × 10^-19 J = 3.3 × 10^6 J
This energy is given out in 1 s, so
power = energy ÷ time = 3.3 × 10^6 J s^-1 = 3.3 × 10^6 W''',
['E = hc ÷ λ','5.897 × 10^-19 J / 5.90 × 10^-19 / 5.9 × 10^-19','3.3 × 10^6 J / 3.30 × 10^6 / 3.3 × 10^6 W'],
'Power needs a time. A number of photons alone gives only energy, so the time of one second is stated here.')

b.W('2.47',EM,'medium',4,'Neon signs give out strong light of wavelength 616 nm. Find\n(a) the frequency of this light\n(b) the distance it travels in 30 s\n(c) the energy of one quantum\n(d) the number of quanta in 2 J of this light.'+HC,
'''(a) ν = c ÷ λ = (3.00 × 10^8 m s^-1) ÷ (616 × 10^-9 m) = 4.87 × 10^14 s^-1
(b) Distance = speed × time = 3.00 × 10^8 m s^-1 × 30 s = 9.0 × 10^9 m
(c) E = hν = 6.626 × 10^-34 J s × 4.87 × 10^14 s^-1 = 3.227 × 10^-19 J
(d) Number of quanta = (2 J) ÷ (3.227 × 10^-19 J) = 6.2 × 10^18''',
['4.87 × 10^14','9.0 × 10^9 m / 9 × 10^9 m','3.227 × 10^-19 J / 3.23 × 10^-19 / 32.27 × 10^-20 / 3.2 × 10^-19','6.2 × 10^18 / 6.20 × 10^18'],
'All light travels at the same speed in vacuum, so part (b) does not depend on the wavelength.')

b.W('2.48',EM,'easy',2,'Light from a faraway star is very weak. A detector receives a total energy of 3.15 × 10^-18 J as light of wavelength 600 nm. About how many photons does it receive?'+HC,
'''Energy of one photon E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (600 × 10^-9 m) = 3.313 × 10^-19 J
Number of photons = (3.15 × 10^-18 J) ÷ (3.313 × 10^-19 J) = 9.5
The number of photons must be a whole number, so it is about 10 photons.''',
['E = hc ÷ λ','3.313 × 10^-19 J / 3.31 × 10^-19','about 10 / 10 photons / 9.5'],
'Photons cannot be split, so the answer is a whole number. The given data work out to 9.5, which is rounded to 10.')

b.W('2.49',EM,'medium',3,'Very short light pulses are used to study molecules in excited states. A source gives pulses of 2 ns and each pulse has 2.5 × 10^15 photons. For a rough estimate, take 2 ns as the period of the radiation. Find the energy of one pulse.'+H,
'''Period T = 2 ns = 2 × 10^-9 s
Frequency ν = 1 ÷ T = 1 ÷ (2 × 10^-9 s) = 5 × 10^8 s^-1
Energy of N photons: E = Nhν
E = 2.5 × 10^15 × 6.626 × 10^-34 J s × 5 × 10^8 s^-1
E = 8.28 × 10^-10 J''',
['1 ÷ T / 1 ÷ period / reciprocal of period','5 × 10^8 / 5.0 × 10^8 / 0.5 × 10^9','E = Nhν / Nhν','8.28 × 10^-10 J / 8.3 × 10^-10'],
'Strictly, how long a pulse lasts does not tell you the frequency of its light. The question must say that 2 ns is taken as the period.')

b.W('2.50',BO,'medium',4,'The longest-wavelength absorption of an atom is a pair of close lines (a doublet) at 589 nm and 589.6 nm. Find the frequency of each line and the energy gap between the two excited states.'+HC,
'''ν = c ÷ λ
Line 1: ν = (3.00 × 10^8 m s^-1) ÷ (589 × 10^-9 m) = 5.093 × 10^14 s^-1
Line 2: ν = (3.00 × 10^8 m s^-1) ÷ (589.6 × 10^-9 m) = 5.088 × 10^14 s^-1
Both lines start from the same lower level, so the gap between the excited states is the difference of the photon energies.
Δν = 5.0934 × 10^14 – 5.0882 × 10^14 = 5.2 × 10^11 s^-1
ΔE = hΔν = 6.626 × 10^-34 J s × 5.2 × 10^11 s^-1 = 3.4 × 10^-22 J''',
['5.093 × 10^14 / 5.09 × 10^14 / 5.0934 × 10^14','5.088 × 10^14 / 5.0882 × 10^14 / 5.09 × 10^14','ΔE = hΔν / difference of the photon energies','3.4 × 10^-22 J / 3.43 × 10^-22 / 3.45 × 10^-22 / 3.44 × 10^-22 / 3.31 × 10^-22'],
'The two frequencies are almost equal, so keep extra digits before you subtract. With early rounding the answer changes a little (3.3 to 3.45 × 10^-22 J).')

b.W('2.51',EM,'hard',5,'The work function of caesium is 1.9 eV.\n(a) Find the threshold wavelength.\n(b) Find the threshold frequency.\n(c) Light of 500 nm falls on caesium. Find the kinetic energy and the velocity of the emitted electron.\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, 1 eV = 1.602 × 10^-19 J, mass of electron = 9.11 × 10^-31 kg.',
'''Work function W₀ = 1.9 × 1.602 × 10^-19 J = 3.04 × 10^-19 J
(a) λ₀ = hc ÷ W₀ = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (3.044 × 10^-19 J)
λ₀ = 6.53 × 10^-7 m = 653 nm
(b) ν₀ = W₀ ÷ h = (3.044 × 10^-19 J) ÷ (6.626 × 10^-34 J s) = 4.59 × 10^14 s^-1
(c) Photon energy = hc ÷ λ = (1.988 × 10^-25 J m) ÷ (500 × 10^-9 m) = 3.976 × 10^-19 J
Kinetic energy = (3.976 – 3.044) × 10^-19 J = 9.32 × 10^-20 J
v = √(2 × kinetic energy ÷ m) = √[(2 × 9.32 × 10^-20) ÷ (9.11 × 10^-31)]
v = 4.52 × 10^5 m s^-1''',
['3.04 × 10^-19 J / 3.044 × 10^-19','653 nm / 652 nm / 652.46 nm / 654 nm / 6.53 × 10^-7 m','4.59 × 10^14 / 4.598 × 10^14 / 4.6 × 10^14','9.32 × 10^-20 J / 9.29 × 10^-20 / 9.3 × 10^-20','4.52 × 10^5 / 4.516 × 10^5 / 4.5 × 10^5'],
'500 nm is shorter than 653 nm, so electrons do come out. The extra energy becomes kinetic energy.')

b.W('2.52',EM,'hard',5,'Sodium metal is exposed to light of different wavelengths and the velocity of the emitted electrons is measured.\n| Wavelength in nm | Velocity in m s^-1 |\n| 500 | 2.55 × 10^5 |\n| 450 | 4.35 × 10^5 |\n| 400 | 5.35 × 10^5 |\nUse the first and the last readings to find (a) the threshold wavelength and (b) the Planck constant.\n(c = 3.00 × 10^8 m s^-1, mass of electron = 9.11 × 10^-31 kg)',
'''Einstein's equation: ½mv^2 = hν – hν₀, with ν = c ÷ λ
At 500 nm: ν = 6.00 × 10^14 s^-1
½mv^2 = ½ × 9.11 × 10^-31 × (2.55 × 10^5)^2 = 2.96 × 10^-20 J
At 400 nm: ν = 7.50 × 10^14 s^-1
½mv^2 = ½ × 9.11 × 10^-31 × (5.35 × 10^5)^2 = 1.304 × 10^-19 J
Subtract the two equations. The term hν₀ cancels.
(1.304 – 0.296) × 10^-19 J = h × (7.50 – 6.00) × 10^14 s^-1
(b) h = (1.008 × 10^-19 J) ÷ (1.50 × 10^14 s^-1) = 6.72 × 10^-34 J s
(a) From the 500 nm reading: ν₀ = ν – (kinetic energy ÷ h)
ν₀ = 6.00 × 10^14 – (2.96 × 10^-20 ÷ 6.72 × 10^-34) = 5.56 × 10^14 s^-1
λ₀ = c ÷ ν₀ = (3.00 × 10^8 m s^-1) ÷ (5.56 × 10^14 s^-1) = 5.40 × 10^-7 m = 540 nm''',
['½mv^2 = hν – hν₀ / hν – hν₀','2.96 × 10^-20 J','1.304 × 10^-19 J / 1.30 × 10^-19','6.72 × 10^-34 J s / 6.7 × 10^-34','540 nm / 5.40 × 10^-7 m / 539 nm / 541 nm'],
'The 450 nm reading does not fit well with the other two. With the 500 and 450 nm readings you would get 531 nm, but then h comes out as 8.5 × 10^-34 J s, far from the true 6.626 × 10^-34 J s.')

b.W('2.53',EM,'medium',3,'Light of wavelength 256.7 nm falls on silver. A voltage of 0.35 V is just enough to stop the emitted electrons. Find the work function of silver in eV.\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, 1 eV = 1.602 × 10^-19 J.',
'''Photon energy E = hc ÷ λ
E = (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (256.7 × 10^-9 m) = 7.74 × 10^-19 J
In eV: E = (7.74 × 10^-19) ÷ (1.602 × 10^-19) = 4.83 eV
The stopping voltage gives the largest kinetic energy: 0.35 V means 0.35 eV.
Work function = 4.83 – 0.35 = 4.48 eV''',
['7.74 × 10^-19 J / 4.83 eV','0.35 eV','4.48 eV / 4.5 eV / 7.18 × 10^-19 J'],
'An electron stopped by V volt had a kinetic energy of V electronvolt. So in eV you can subtract directly.')

b.W('2.54',EM,'hard',4,'A photon of wavelength 150 pm hits an atom and knocks out an inner electron with a velocity of 1.5 × 10^7 m s^-1. Find the energy, in eV, with which the electron was held by the nucleus.\nUse h = 6.626 × 10^-34 J s, c = 3.00 × 10^8 m s^-1, 1 eV = 1.602 × 10^-19 J, mass of electron = 9.11 × 10^-31 kg.',
'''Photon energy = hc ÷ λ
= (6.626 × 10^-34 J s × 3.00 × 10^8 m s^-1) ÷ (150 × 10^-12 m) = 1.325 × 10^-15 J
Kinetic energy = ½mv^2 = ½ × 9.11 × 10^-31 kg × (1.5 × 10^7 m s^-1)^2 = 1.025 × 10^-16 J
Binding energy = photon energy – kinetic energy
= (13.25 – 1.025) × 10^-16 J = 1.223 × 10^-15 J
In eV: (1.223 × 10^-15) ÷ (1.602 × 10^-19) = 7.63 × 10^3 eV''',
['1.325 × 10^-15 J / 13.25 × 10^-16','1.025 × 10^-16 J / 1.02 × 10^-16','photon energy – kinetic energy','7.63 × 10^3 eV / 7.6 × 10^3 eV / 1.223 × 10^-15 J / 1.22 × 10^-15 J'],
'It is the same idea as the photoelectric effect. Inner electrons are held thousands of times more strongly than outer ones, so an X-ray photon is needed.')

b.W('2.55',BO,'medium',3,'In the Paschen series the electron falls from an orbit n to the orbit n = 3. The frequency is ν = 3.29 × 10^15 Hz × (1/3^2 – 1/n^2). One line of this series is seen at 1285 nm. Find n and the region of the spectrum. (c = 3.00 × 10^8 m s^-1)',
'''ν = c ÷ λ = (3.00 × 10^8 m s^-1) ÷ (1285 × 10^-9 m) = 2.335 × 10^14 s^-1
Put this in the formula:
2.335 × 10^14 = 3.29 × 10^15 × (1/9 – 1/n^2)
1/9 – 1/n^2 = 0.0710
1/n^2 = 0.1111 – 0.0710 = 0.0401
n^2 = 24.9, which is 25, so n = 5
1285 nm is longer than 750 nm (red light), so the line is in the infrared region.''',
['2.335 × 10^14 / 2.33 × 10^14 / 2.334 × 10^14','0.0710 / 0.071','n = 5','infrared'],
'n must be a whole number, so 24.9 means 25. All the lines of the Paschen series are in the infrared region.')

b.W('2.56',BO,'hard',4,'In a hydrogen atom the electron falls from an orbit of radius 1.3225 nm to an orbit of radius 211.6 pm. Find the wavelength of the light. Name the series and the region of the spectrum.\nThe first orbit has a radius of 52.9 pm. Rydberg constant = 1.097 × 10^7 m^-1.',
'''For hydrogen r_n = 52.9 pm × n^2
Starting orbit: n^2 = 1322.5 ÷ 52.9 = 25, so n = 5
Final orbit: n^2 = 211.6 ÷ 52.9 = 4, so n = 2
1/λ = 1.097 × 10^7 m^-1 × (1/2^2 – 1/5^2) = 1.097 × 10^7 × 0.21
1/λ = 2.304 × 10^6 m^-1
λ = 4.34 × 10^-7 m = 434 nm
The jump ends at n = 2, so it is in the Balmer series. 434 nm is in the visible region.''',
['n = 5','n = 2','434 nm / 4.34 × 10^-7 m','Balmer','visible'],
'Use the radius to find n first: r is proportional to n^2. Put both radii in pm before you divide.')

b.W('2.57',DU,'easy',2,'Electron microscopes use the wave nature of electrons to give highly magnified images. If the electrons move at 1.6 × 10^6 m s^-1, what is their de Broglie wavelength in pm?\nUse h = 6.626 × 10^-34 J s, mass of electron = 9.11 × 10^-31 kg.',
'''λ = h ÷ mv
λ = (6.626 × 10^-34 J s) ÷ (9.11 × 10^-31 kg × 1.6 × 10^6 m s^-1)
λ = 4.55 × 10^-10 m = 455 pm''',
['λ = h ÷ mv','4.55 × 10^-10 m / 4.546 × 10^-10','455 pm / 454.6 pm / 0.455 nm'],
'This wavelength is about 1000 times shorter than that of visible light, so much smaller details can be seen.')

b.W('2.58',DU,'easy',2,'Beams of neutrons can also be used to find the structure of molecules. What velocity must a neutron have for its wavelength to be 800 pm?\nUse h = 6.626 × 10^-34 J s, mass of neutron = 1.675 × 10^-27 kg.',
'''From λ = h ÷ mv, v = h ÷ mλ
λ = 800 pm = 8.00 × 10^-10 m
v = (6.626 × 10^-34 J s) ÷ (1.675 × 10^-27 kg × 8.00 × 10^-10 m)
v = 494.5 m s^-1''',
['v = h ÷ mλ / λ = h ÷ mv','8.00 × 10^-10 m / 8 × 10^-10 m / 800 × 10^-12 m','494.5 m s^-1 / 494 m s^-1 / 495 m s^-1'],
'A neutron is about 1800 times heavier than an electron, so it needs a much lower speed for the same wavelength.')

b.W('2.59',DU,'easy',2,'The electron in the first Bohr orbit moves at 2.19 × 10^6 m s^-1. Find its de Broglie wavelength in pm.\nUse h = 6.626 × 10^-34 J s, mass of electron = 9.11 × 10^-31 kg.',
'''λ = h ÷ mv
λ = (6.626 × 10^-34 J s) ÷ (9.11 × 10^-31 kg × 2.19 × 10^6 m s^-1)
λ = 3.32 × 10^-10 m = 332 pm''',
['λ = h ÷ mv','3.32 × 10^-10 m','332 pm / 0.332 nm / 3.32 Å'],
'This equals the circumference of the first orbit, 2π × 52.9 pm = 332 pm. One full wave fits in the first orbit.')

b.W('2.60',DU,'easy',2,'A proton that is accelerated through 1000 V moves at 4.37 × 10^5 m s^-1. Suppose a hockey ball of mass 0.1 kg moved with this same velocity. What would be its de Broglie wavelength?'+H,
'''λ = h ÷ mv, where m is the mass of the ball.
λ = (6.626 × 10^-34 J s) ÷ (0.1 kg × 4.37 × 10^5 m s^-1)
λ = 1.516 × 10^-38 m''',
['λ = h ÷ mv','0.1 kg','1.516 × 10^-38 m / 1.52 × 10^-38'],
'Use the mass of the ball, not of the proton. The voltage of 1000 V is extra data and is not needed.')

b.W('2.61',DU,'hard',4,'The position of an electron is known to within ±0.002 nm.\n(a) Find the least uncertainty in its momentum.\n(b) Suppose the momentum of the electron is h ÷ (4π × 0.05 nm). Is there any problem in giving this value?\nUse h = 6.626 × 10^-34 J s, π = 3.14.',
'''(a) Δx = 0.002 nm = 2 × 10^-12 m
Δp = h ÷ (4πΔx)
Δp = (6.626 × 10^-34 J s) ÷ (4 × 3.14 × 2 × 10^-12 m) = 2.64 × 10^-23 kg m s^-1
(b) p = h ÷ (4π × 0.05 nm) = (6.626 × 10^-34 J s) ÷ (4 × 3.14 × 5 × 10^-11 m)
p = 1.06 × 10^-24 kg m s^-1
The uncertainty (2.64 × 10^-23) is 25 times larger than the momentum itself (1.06 × 10^-24).
So yes, there is a problem. This value of momentum cannot be defined.''',
['Δp = h ÷ (4πΔx)','2.64 × 10^-23 / 2.63 × 10^-23 / 2.637 × 10^-23 / 2.6 × 10^-23','1.06 × 10^-24 / 1.05 × 10^-24 / 1.055 × 10^-24','uncertainty is larger than the momentum / 25 times larger / uncertainty is greater','cannot be defined / no meaning / not possible'],
'A value has meaning only if its uncertainty is smaller than the value itself.')

b.W('2.62',QN,'medium',4,'Six electrons, each in a many-electron atom, have the quantum numbers below. Arrange them in order of increasing energy. Say which of them have the same energy.\n1. n = 4, l = 2, m_l = –2, m_s = –½\n2. n = 3, l = 2, m_l = 1, m_s = +½\n3. n = 4, l = 1, m_l = 0, m_s = +½\n4. n = 3, l = 2, m_l = –2, m_s = –½\n5. n = 3, l = 1, m_l = –1, m_s = +½\n6. n = 4, l = 1, m_l = 0, m_s = +½',
'''In a many-electron atom, a lower (n + l) means a lower energy. If (n + l) is the same, the orbital with lower n has lower energy.
1 is in 4d: n + l = 6
2 is in 3d: n + l = 5
3 is in 4p: n + l = 5
4 is in 3d: n + l = 5
5 is in 3p: n + l = 4
6 is in 4p: n + l = 5
For n + l = 5, 3d has lower n than 4p, so 3d is lower.
Order: 3p < 3d < 4p < 4d
So 5 < 2 = 4 < 3 = 6 < 1
2 and 4 have the same energy, and 3 and 6 have the same energy.''',
['n + l','3p < 3d < 4p < 4d','5 < 2 = 4 < 3 = 6 < 1 / 5 < 4 = 2 < 6 = 3 < 1'],
'm_l and m_s do not change the energy; only n and l matter here. Sets 3 and 6 are exactly the same, so these two electrons cannot be in one and the same atom (Pauli principle).')

b.W('2.63',EC,'easy',2,'A bromine atom has 35 electrons. Among them, 6 are in the 2p subshell, 6 in the 3p subshell and 5 in the 4p subshell. Which of these electrons feel the lowest effective nuclear charge? Why?',
'''The 4p electrons feel the lowest effective nuclear charge.
4p has the largest n, so these electrons are farthest from the nucleus.
They are also shielded by all the electrons in the inner shells (n = 1, 2 and 3).
So the pull of the nucleus on them is the weakest.''',
['4p electrons / 4p','farthest from the nucleus / far from the nucleus / largest n','shielded / shielding / screening'],
'Effective nuclear charge is the charge left after the shielding by other electrons. For the same type of orbital it falls as n goes up.')

b.W('2.64',EC,'medium',3,'In each pair, which orbital feels the larger effective nuclear charge? Give a reason.\n(i) 2s and 3s\n(ii) 4d and 4f\n(iii) 3d and 3p',
'''(i) 2s. It has a lower n, so it is closer to the nucleus and is shielded less.
(ii) 4d. For the same n, an orbital with lower l goes closer to the nucleus (it penetrates more). So 4d is shielded less than 4f.
(iii) 3p. For the same n, 3p (l = 1) penetrates more than 3d (l = 2), so it is shielded less.''',
['(i) 2s / 2s','(ii) 4d / 4d','(iii) 3p / 3p','penetrates more / closer to the nucleus / shielded less / less shielding'],
'For the same shell the order of effective nuclear charge is s > p > d > f. For the same type of orbital the lower shell wins.')

b.W('2.65',EC,'easy',2,'In both Al and Si the unpaired electrons are in 3p orbitals. In which atom do these electrons feel a larger effective nuclear charge? Explain. (Z: Al = 13, Si = 14)',
'''Silicon.
Al is [Ne] 3s^2 3p^1 and Si is [Ne] 3s^2 3p^2.
The nucleus of Si has 14 protons and that of Al has 13.
The inner electrons are the same in both. The extra 3p electron in Si is in the same subshell, so it shields only a little.
So the 3p electrons of Si are pulled more strongly by the nucleus.''',
['silicon / Si','14 protons / more protons / higher nuclear charge / larger nuclear charge','shields only a little / poor shielding / same inner electrons / inner electrons are the same'],
'Across a period the nuclear charge rises faster than the shielding. So the effective nuclear charge increases.')

b.W('2.66',EC,'medium',5,'How many unpaired electrons does each atom have?\n(a) P (Z = 15)\n(b) Si (Z = 14)\n(c) Cr (Z = 24)\n(d) Fe (Z = 26)\n(e) Kr (Z = 36)',
'''Write the outer configuration and use Hund's rule: electrons pair up only after each orbital of the subshell has one.
(a) P: [Ne] 3s^2 3p^3, three electrons in three p orbitals: 3 unpaired
(b) Si: [Ne] 3s^2 3p^2: 2 unpaired
(c) Cr: [Ar] 3d^5 4s^1, five in 3d and one in 4s: 6 unpaired
(d) Fe: [Ar] 3d^6 4s^2, one pair and four single electrons in 3d: 4 unpaired
(e) Kr: [Ar] 3d^10 4s^2 4p^6, all subshells full: 0 unpaired''',
['3 unpaired','2 unpaired','3d^5 4s^1 / 6 unpaired','4 unpaired','0 unpaired / zero / all paired / no unpaired'],
'Chromium is 3d^5 4s^1 and not 3d^4 4s^2, because a half-filled d subshell is more stable. That gives 6 unpaired electrons and not 4.')

b.W('2.67',QN,'easy',2,'(a) How many subshells are there in the shell n = 4?\n(b) When all these subshells are full, how many of the electrons have m_s = –½?',
'''(a) For n = 4, l can be 0, 1, 2 and 3.
So there are 4 subshells: 4s, 4p, 4d and 4f.
(b) Number of orbitals = n^2 = 4^2 = 16
A full orbital has two electrons: one with m_s = +½ and one with m_s = –½.
So 16 electrons have m_s = –½.''',
['4 subshells / four subshells','4s, 4p, 4d and 4f / l can be 0, 1, 2 and 3','n^2 / 1 + 3 + 5 + 7','16 electrons / = 16'],
'A shell has n subshells and n^2 orbitals. The number of electrons with one kind of spin equals the number of orbitals.')
