import re
K={
'react':r"balanced (?:chemical )?equation|balance the|decompos|displacement|combination reaction|redox|oxidi[sz]ed|oxidation|reduced|reducing agent|oxidi[sz]ing|exothermic|endothermic|precipitat|rancid|corrosion|silver (?:chloride|bromide)|lead nitrate|ferrous sulphate|quick ?lime|slaked|electrolysis of water|magnesium ribbon|barium chloride|copper oxide|chemical equation|chemical change",
'acid':r"\bacid|\bbase\b|\bbases\b|alkali|\bpH\b|litmus|indicator|phenolphthalein|methyl orange|neutrali[sz]|\bsalt|baking|washing soda|bleaching|plaster of paris|gypsum|chlor-?alkali|brine|antacid|water of crystalli[sz]ation|sodium hydrogen ?carbonate|NaHCO|hydronium|olfactory|dilut|tooth|bee sting|tartaric",
'metal':r"\bmetals?\b|non-?metal|reactivity series|ore\b|ores\b|roast|calcin|thermi[ct]|alloy|amalgam|galvani[sz]|anodi[sz]|malleab|ductil|electrolytic refin|ionic compound|electrovalent|amphoteric|aqua regia|cinnabar|aluminium|sodium|zinc|iron|copper|rust|sonorous|lustr|conductor of (?:heat|electricity)|steam|kerosene",
'carbon':r"carbon compound|covalent|catenation|homologous|functional group|alkane|alkene|alkyne|ethan(?:ol|oic)|ethene|methane|esterif|ester|saponif|soap|detergent|micelle|hydrogenation|isomer|hydrocarbon|saturated|unsaturated|structural formula|electron dot|graphite|diamond|fullerene|buckminster|propan|butan|vinegar|glacial|IUPAC|benzene|cyclohexane|tetravalen|\bC ?_?\d ?H|versatile|chlorine in (?:the presence of )?sunlight|scum|hard water",
'phys':r"lens|mirror|current|resist|magnet|refract|focal|ohm|volt|ammeter|circuit|image|rainbow|prism|solenoid|dispersion|scatter|power of|fuse|electric field|ray\b|light\b",
'biol':r"plant|blood|heart|cell\b|gene|mendel|hormone|reproduc|flower|kidney|neuron|brain|digest|enzyme|chromosome|ecosystem|food chain|ozone|waste|DNA|trait|pollen|auxin|excret|respirat|photosynth|trophic|contracept|ovar|uter|reflex|leaf|stomata|organism",
}
K={k:re.compile(v,re.I) for k,v in K.items()}
