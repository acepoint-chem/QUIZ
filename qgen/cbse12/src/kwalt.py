# extra accepted wordings for key points: shown text -> alternatives (any one counts)
A={
'Br2, FeBr3 then Na / Fittig':'FeBr3','Br2, FeBr3 before nitration':'FeBr3',
'I on C-3 and C(CH3)3 on C-4 of heptane':'CH3CH2CH(I)','BrCH2CH=CHCH2Br':'BrCH2-CH=CH-CH2Br/BrCH2 CH CH CH2Br','ring: Br, CH3 (C-2), sec-butyl (C-4)':'benzene ring',
'HI not available for the alcohol':'no HI','equivalent hydrogens':'equivalent/types of H','CH3Cl < CH3Br < CH2Br2 < CHBr3':'chloromethane bromomethane dibromomethane bromoform','branching lowers b.p.':'branched',
'1-bromo-3-methylbutane':'(CH3)2CHCH2CH2Br','steric hindrance':'crowding/crowded/crowd/hindrance/bulky','Br and Cl para':'opposite/1,4/para','Cl and C2H5 at 1,4 on cyclohexane':'cyclohexane ring','ICH2CH(C6H4Cl)(CH2)5CH3':'ICH2',
'CH3CHBrCH2CH3':'CH3CH(Br)CH2CH3','I on C-3, C(CH3)3 on C-4':'CH3CH2CH(I)','Br, CH3, sec-butyl at 1,2,4':'benzene ring','dipoles cancel or oppose':'cancel/oppose/opposes',
'NaI or KI with H3PO4 / HI':'H3PO4','NaI in dry acetone':'dry acetone','HBr with peroxide':'peroxide','less steric hindrance':'crowding/crowded/hindrance/not crowded','HC≡CNa + C2H5Cl':'CNa',
'alc. KOH on 1,2-dibromoethane':'BrCH2CH2Br/alc KOH','Br2 then alc. KOH and NaNH2':'NaNH2','Na, dry ether / Wurtz':'2Na/dry ether','Br- leaves':'Br-/leaves','rate depends on both':'rate',
'fits better in the crystal lattice':'crystal lattice/lattice/packing','nitration, NaOH 443 K':'443 K','substitution gives alcohol':'substitution/alcohol/replace','alkoxide RO- stronger base':'stronger base/strong base/alkoxide',
'liberates free iodine':'free iodine/iodine','repulsion of nucleophile by the ring':'repels/repulsion','generates the electrophile':'electrophile','C-O bond partial double bond':'partial double bond','less energy released':'energy',
'B = CH3CHBrCH2CH3':'2-bromobutane/CH3CH(Br)CH2CH3','(CH3)3CCH2Br':'(CH3)3C-CH2-Br/ch3 3c ch2 br','partial double bond character of C-O':'partial double bond','hard to break':'does not break/difficult/stronger',
'n-propyl carbocation not stabilised':'no resonance/n-propyl carbocation','reacts with water':'water/moisture','ionisation of C-X':'ionises/ionisation/ions','solvation of ions':'solvates/solvation/solvated','bromine water decolourised':'bromine water/Br2',
'C6H5-C6H5':'biphenyl/diphenyl','NaNO2 + HBr, 273-278 K':'NaNO2','diazonium salt':'diazonium/diazotisation/N2+Br-','NO2 withdraws electrons':'electron-withdrawing/withdrawing/withdraws/pull electrons','crowding stops back attack':'block/crowded/hindrance',
'Cl- attacks':'Cl-','Markovnikov':'tertiary carbocation','C2H5Cl or C2H5Br first':'C2H5Cl/C2H5Br','carbon end':'carbon','C-C bond more stable than C-N':'more stable/stronger','secondary: depends on the base':'secondary',
'β-hydrogen needed':'hydrogen','ozone depletion':'ozone','sp2 carbon':'sp2/sp²','phenyl cation unstable':'phenyl cation','repulsion by the ring':'repels/repulsion','Y: SN2, back attack':'SN2/opposite','CH3CH=C(CH3)CH(Br)CH3':'ch3 ch c ch3 ch br ch3/CH3-CH=C(CH3)-CH(Br)-CH3',
'non-superimposable on mirror image':'superimposed/superimposable/mirror image','attack from both sides':'either side/both sides','C-O partial double bond':'partial double bond','hydrogen bonds of water':'hydrogen bonds','iodide better leaving group':'leaving group',
'RO- strong base, β-hydrogen':'strong base/stronger bases/alkoxide','p-chloroacetophenone major':'4-chlorophenyl/chloroacetophenone','R-I + NaX':'NaX/alkyl iodide/alkyl iodides','NaX precipitates':'precipitates/insoluble/does not dissolve/settles','Na, dry ether':'dry ether/2Na',
'alcoholic KOH':'KOH','stabilises the negative intermediate / carbanion':'stabilises/negatively charged','electron withdrawing':'withdraws electrons/withdrawing','intermediate carbanion stabilised by resonance':'stabilised','CH2=CHCH(Br)CH3':'ch2 ch ch br ch3/CH2=CH-CH(Br)-CH3',
'attack through C or N':'nitrogen/ambident','rotations cancel':'cancelled/cancel','+R opposes -I':'+R/opposes','C6H5CH=CHCH3':'1-phenylpropene/phenylpropene','ring with Cl and C2H5 at 1,4':'cyclohexane ring','(CH3)3CI, better leaving group':'leaving group/C-I'}
import re
def kwfix(k):
    k=re.sub(r'(?<=\S)/(?=\S)',', ',k)
    k=k.replace('S_N','SN')
    return k+'/'+A[k] if k in A else k
