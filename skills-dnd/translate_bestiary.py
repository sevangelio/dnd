#!/usr/bin/env python3
"""Translate D&D 5e SRD bestiary files from English to Spanish."""

import re
import sys

# ============================================================
# CREATURE NAME DICTIONARIES
# ============================================================

ANIMAL_NAMES = {
    "Allosaurus": "Alosaurio",
    "Ankylosaurus": "Anquilosaurio",
    "Ape": "Simio",
    "Archelon": "Arquelón",
    "Baboon": "Babuino",
    "Badger": "Tejón",
    "Bat": "Murciélago",
    "Black Bear": "Oso negro",
    "Blood Hawk": "Halcón sanguinario",
    "Boar": "Jabalí",
    "Brown Bear": "Oso pardo",
    "Camel": "Camello",
    "Cat": "Gato",
    "Constrictor Snake": "Serpiente constrictora",
    "Crab": "Cangrejo",
    "Crocodile": "Cocodrilo",
    "Deer": "Ciervo",
    "Dire Wolf": "Lobo terrible",
    "Draft Horse": "Caballo de tiro",
    "Eagle": "Águila",
    "Elephant": "Elefante",
    "Elk": "Alce",
    "Flying Snake": "Serpiente voladora",
    "Frog": "Rana",
    "Giant Ape": "Simio gigante",
    "Giant Badger": "Tejón gigante",
    "Giant Bat": "Murciélago gigante",
    "Giant Boar": "Jabalí gigante",
    "Giant Centipede": "Ciempiés gigante",
    "Giant Constrictor Snake": "Serpiente constrictora gigante",
    "Giant Crab": "Cangrejo gigante",
    "Giant Crocodile": "Cocodrilo gigante",
    "Giant Eagle": "Águila gigante",
    "Giant Elk": "Alce gigante",
    "Giant Fire Beetle": "Escarabajo de fuego gigante",
    "Giant Frog": "Rana gigante",
    "Giant Goat": "Cabra gigante",
    "Giant Hyena": "Hiena gigante",
    "Giant Lizard": "Lagarto gigante",
    "Giant Octopus": "Pulpo gigante",
    "Giant Owl": "Búho gigante",
    "Giant Rat": "Rata gigante",
    "Giant Scorpion": "Escorpión gigante",
    "Giant Seahorse": "Caballito de mar gigante",
    "Giant Shark": "Tiburón gigante",
    "Giant Spider": "Araña gigante",
    "Giant Toad": "Sapo gigante",
    "Giant Venomous Snake": "Serpiente venenosa gigante",
    "Giant Vulture": "Buitre gigante",
    "Giant Wasp": "Avispa gigante",
    "Giant Weasel": "Comadreja gigante",
    "Giant Wolf Spider": "Araña lobo gigante",
    "Goat": "Cabra",
    "Hawk": "Halcón",
    "Hippopotamus": "Hipopótamo",
    "Hunter Shark": "Tiburón cazador",
    "Hyena": "Hiena",
    "Jackal": "Chacal",
    "Killer Whale": "Orca",
    "Lion": "León",
    "Lizard": "Lagarto",
    "Mammoth": "Mamut",
    "Mastiff": "Mastín",
    "Mule": "Mula",
    "Octopus": "Pulpo",
    "Owl": "Búho",
    "Panther": "Pantera",
    "Piranha": "Piraña",
    "Plesiosaurus": "Plesiosaurio",
    "Polar Bear": "Oso polar",
    "Pony": "Poni",
    "Pteranodon": "Pteranodón",
    "Rat": "Rata",
    "Raven": "Cuervo",
    "Reef Shark": "Tiburón de arrecife",
    "Rhinoceros": "Rinoceronte",
    "Riding Horse": "Caballo de montar",
    "Saber-Toothed Tiger": "Tigre dientes de sable",
    "Scorpion": "Escorpión",
    "Seahorse": "Caballito de mar",
    "Spider": "Araña",
    "Swarm of Bats": "Enjambre de murciélagos",
    "Swarm of Insects": "Enjambre de insectos",
    "Swarm of Piranhas": "Enjambre de pirañas",
    "Swarm of Rats": "Enjambre de ratas",
    "Swarm of Ravens": "Enjambre de cuervos",
    "Swarm of Venomous Snakes": "Enjambre de serpientes venenosas",
    "Tiger": "Tigre",
    "Triceratops": "Triceratops",
    "Tyrannosaurus Rex": "Tiranosaurio rex",
    "Venomous Snake": "Serpiente venenosa",
    "Vulture": "Buitre",
    "Warhorse": "Caballo de guerra",
    "Weasel": "Comadreja",
    "Wolf": "Lobo",
}

MONSTER_NAMES = {
    # ## level headings (group headings)
    "Monsters A–Z": "Monstruos A–Z",
    "Animated Objects": "Objetos animados",
    "Awakened Plants": "Plantas despiertas",
    "Black Dragons": "Dragones negros",
    "Blue Dragons": "Dragones azules",
    "Brass Dragons": "Dragones de latón",
    "Bronze Dragons": "Dragones de bronce",
    "Copper Dragons": "Dragones de cobre",
    "Gold Dragons": "Dragones de oro",
    "Green Dragons": "Dragones verdes",
    "Red Dragons": "Dragones rojos",
    "Silver Dragons": "Dragones de plata",
    "White Dragons": "Dragones blancos",
    "Bandits": "Bandidos",
    "Bugbears": "Bugbears",
    "Cultists": "Cultistas",
    "Fungi": "Hongos",
    "Goblins": "Goblins",
    "Guards": "Guardias",
    "Hobgoblins": "Hobgoblins",
    "Mages": "Magos",
    "Mephits": "Mefits",
    "Mummies": "Momias",
    "Pirates": "Piratas",
    "Priests": "Sacerdotes",
    "Skeletons": "Esqueletos",
    "Sphinxes": "Esfinges",
    "Toughs": "Matones",
    "Vampires": "Vampiros",
    "Warriors": "Guerreros",
    "Zombies": "Zombis",
    # ### level headings (individual stat blocks)
    "Aboleth": "Aboleth",
    "Air Elemental": "Elemental de aire",
    "Animated Armor": "Armadura animada",
    "Animated Flying Sword": "Espada voladora animada",
    "Animated Rug of Smothering": "Alfombra sofocante animada",
    "Ankheg": "Ankheg",
    "Assassin": "Asesino",
    "Awakened Shrub": "Arbusto despierto",
    "Awakened Tree": "Árbol despierto",
    "Axe Beak": "Pico hacha",
    "Azer Sentinel": "Centinela azer",
    "Balor": "Balor",
    "Bandit Captain": "Capitán bandido",
    "Bandit": "Bandido",
    "Barbed Devil": "Diablo barbado",
    "Basilisk": "Basilisco",
    "Bearded Devil": "Diablo barbudo",
    "Behir": "Behir",
    "Berserker": "Berserker",
    "Black Dragon Wyrmling": "Cría de dragón negro",
    "Young Black Dragon": "Dragón negro joven",
    "Adult Black Dragon": "Dragón negro adulto",
    "Ancient Black Dragon": "Dragón negro anciano",
    "Black Pudding": "Pudín negro",
    "Blink Dog": "Perro intermitente",
    "Blue Dragon Wyrmling": "Cría de dragón azul",
    "Young Blue Dragon": "Dragón azul joven",
    "Adult Blue Dragon": "Dragón azul adulto",
    "Ancient Blue Dragon": "Dragón azul anciano",
    "Bone Devil": "Diablo óseo",
    "Brass Dragon Wyrmling": "Cría de dragón de latón",
    "Young Brass Dragon": "Dragón de latón joven",
    "Adult Brass Dragon": "Dragón de latón adulto",
    "Ancient Brass Dragon": "Dragón de latón anciano",
    "Bronze Dragon Wyrmling": "Cría de dragón de bronce",
    "Young Bronze Dragon": "Dragón de bronce joven",
    "Adult Bronze Dragon": "Dragón de bronce adulto",
    "Ancient Bronze Dragon": "Dragón de bronce anciano",
    "Bugbear Stalker": "Bugbear acechador",
    "Bugbear Warrior": "Bugbear guerrero",
    "Bulette": "Bulette",
    "Centaur Trooper": "Centauro soldado",
    "Chain Devil": "Diablo de cadenas",
    "Chimera": "Quimera",
    "Chuul": "Chuul",
    "Clay Golem": "Gólem de arcilla",
    "Cloaker": "Embozado",
    "Cloud Giant": "Gigante de las nubes",
    "Cockatrice": "Cocatriz",
    "Commoner": "Plebeyo",
    "Copper Dragon Wyrmling": "Cría de dragón de cobre",
    "Young Copper Dragon": "Dragón de cobre joven",
    "Adult Copper Dragon": "Dragón de cobre adulto",
    "Ancient Copper Dragon": "Dragón de cobre anciano",
    "Couatl": "Couatl",
    "Swarm of Crawling Claws": "Enjambre de garras reptantes",
    "Crawling Claw": "Garra reptante",
    "Cultist Fanatic": "Fanático del culto",
    "Cultist": "Cultista",
    "Darkmantle": "Mantoscuro",
    "Death Dog": "Perro de la muerte",
    "Deva": "Deva",
    "Djinni": "Djinn",
    "Doppelganger": "Doppelgänger",
    "Dragon Turtle": "Tortuga dragón",
    "Dretch": "Dretch",
    "Drider": "Drider",
    "Druid": "Druida",
    "Dryad": "Dríade",
    "Earth Elemental": "Elemental de tierra",
    "Efreeti": "Efrit",
    "Erinyes": "Erinias",
    "Ettercap": "Ettercap",
    "Ettin": "Ettin",
    "Fire Elemental": "Elemental de fuego",
    "Fire Giant": "Gigante de fuego",
    "Flesh Golem": "Gólem de carne",
    "Frost Giant": "Gigante de escarcha",
    "Shrieker Fungus": "Hongo chillón",
    "Violet Fungus": "Hongo violeta",
    "Gargoyle": "Gárgola",
    "Gelatinous Cube": "Cubo gelatinoso",
    "Ghast": "Ghast",
    "Ghost": "Fantasma",
    "Ghoul": "Necrófago",
    "Gibbering Mouther": "Susurrador demente",
    "Glabrezu": "Glabrezu",
    "Gladiator": "Gladiador",
    "Gnoll Warrior": "Gnoll guerrero",
    "Goblin Minion": "Goblin esbirro",
    "Goblin Warrior": "Goblin guerrero",
    "Goblin Boss": "Jefe goblin",
    "Gold Dragon Wyrmling": "Cría de dragón de oro",
    "Young Gold Dragon": "Dragón de oro joven",
    "Adult Gold Dragon": "Dragón de oro adulto",
    "Ancient Gold Dragon": "Dragón de oro anciano",
    "Gorgon": "Gorgón",
    "Gray Ooze": "Cieno gris",
    "Green Dragon Wyrmling": "Cría de dragón verde",
    "Young Green Dragon": "Dragón verde joven",
    "Adult Green Dragon": "Dragón verde adulto",
    "Ancient Green Dragon": "Dragón verde anciano",
    "Green Hag": "Bruja verde",
    "Grick": "Grick",
    "Griffon": "Grifo",
    "Grimlock": "Grimlock",
    "Guardian Naga": "Naga guardiana",
    "Guard Captain": "Capitán de la guardia",
    "Guard": "Guardia",
    "Half-Dragon": "Medio dragón",
    "Harpy": "Arpía",
    "Hell Hound": "Sabueso infernal",
    "Hezrou": "Hezrou",
    "Hill Giant": "Gigante de las colinas",
    "Hippogriff": "Hipogrifo",
    "Hobgoblin Captain": "Capitán hobgoblin",
    "Hobgoblin Warrior": "Hobgoblin guerrero",
    "Homunculus": "Homúnculo",
    "Horned Devil": "Diablo cornudo",
    "Hydra": "Hidra",
    "Ice Devil": "Diablo de hielo",
    "Imp": "Diablillo",
    "Incubus": "Íncubo",
    "Invisible Stalker": "Acechador invisible",
    "Iron Golem": "Gólem de hierro",
    "Knight": "Caballero",
    "Kobold Warrior": "Kobold guerrero",
    "Kraken": "Kraken",
    "Lamia": "Lamia",
    "Lemure": "Lémur",
    "Lich": "Lich",
    "Archmage": "Archimago",
    "Mage": "Mago",
    "Magmin": "Magmin",
    "Manticore": "Mantícora",
    "Marilith": "Marilith",
    "Medusa": "Medusa",
    "Dust Mephit": "Mefit de polvo",
    "Ice Mephit": "Mefit de hielo",
    "Magma Mephit": "Mefit de magma",
    "Steam Mephit": "Mefit de vapor",
    "Merfolk Skirmisher": "Escaramuzador merfolk",
    "Merrow": "Merrow",
    "Mimic": "Mímico",
    "Minotaur of Baphomet": "Minotauro de Baphomet",
    "Mummy Lord": "Señor momia",
    "Mummy": "Momia",
    "Nalfeshnee": "Nalfeshnee",
    "Night Hag": "Bruja nocturna",
    "Nightmare": "Pesadilla",
    "Noble": "Noble",
    "Ochre Jelly": "Jalea ocre",
    "Ogre": "Ogro",
    "Oni": "Oni",
    "Otyugh": "Otyugh",
    "Owlbear": "Oso lechuza",
    "Pegasus": "Pegaso",
    "Phase Spider": "Araña de fase",
    "Pirate Captain": "Capitán pirata",
    "Pirate": "Pirata",
    "Pit Fiend": "Infernal del pozo",
    "Planetar": "Planetar",
    "Priest Acolyte": "Acólito sacerdote",
    "Priest": "Sacerdote",
    "High Priest": "Sumo sacerdote",
    "Pseudodragon": "Pseudodragón",
    "Purple Worm": "Gusano púrpura",
    "Quasit": "Quasit",
    "Rakshasa": "Rakshasa",
    "Red Dragon Wyrmling": "Cría de dragón rojo",
    "Young Red Dragon": "Dragón rojo joven",
    "Adult Red Dragon": "Dragón rojo adulto",
    "Ancient Red Dragon": "Dragón rojo anciano",
    "Remorhaz": "Remorhaz",
    "Roc": "Roc",
    "Roper": "Roper",
    "Rust Monster": "Monstruo de óxido",
    "Sahuagin Warrior": "Sahuagin guerrero",
    "Salamander": "Salamandra",
    "Satyr": "Sátiro",
    "Scout": "Explorador",
    "Sea Hag": "Bruja marina",
    "Shadow": "Sombra",
    "Shambling Mound": "Montículo ambulante",
    "Shield Guardian": "Guardián escudo",
    "Silver Dragon Wyrmling": "Cría de dragón de plata",
    "Young Silver Dragon": "Dragón de plata joven",
    "Adult Silver Dragon": "Dragón de plata adulto",
    "Ancient Silver Dragon": "Dragón de plata anciano",
    "Warhorse Skeleton": "Esqueleto de caballo de guerra",
    "Minotaur Skeleton": "Esqueleto de minotauro",
    "Skeleton": "Esqueleto",
    "Solar": "Solar",
    "Specter": "Espectro",
    "Sphinx of Wonder": "Esfinge de las maravillas",
    "Sphinx of Lore": "Esfinge del saber",
    "Sphinx of Valor": "Esfinge del valor",
    "Spirit Naga": "Naga espiritual",
    "Sprite": "Sprite",
    "Spy": "Espía",
    "Stirge": "Estirge",
    "Stone Giant": "Gigante de piedra",
    "Stone Golem": "Gólem de piedra",
    "Storm Giant": "Gigante de las tormentas",
    "Succubus": "Súcubo",
    "Tarrasque": "Tarrasque",
    "Tough Boss": "Jefe matón",
    "Tough": "Matón",
    "Treant": "Treant",
    "Troll Limb": "Extremidad de trol",
    "Troll King": "Rey trol",
    "Troll": "Trol",
    "Unicorn": "Unicornio",
    "Vampire Familiar": "Familiar vampírico",
    "Vampire Spawn": "Engendro vampírico",
    "Vampire": "Vampiro",
    "Vrock": "Vrock",
    "Warrior Infantry": "Guerrero de infantería",
    "Warrior Veteran": "Guerrero veterano",
    "Water Elemental": "Elemental de agua",
    "Werebear": "Oso licántropo",
    "Wereboar": "Jabalí licántropo",
    "Wererat": "Rata licántropa",
    "Weretiger": "Tigre licántropo",
    "Werewolf": "Hombre lobo",
    "White Dragon Wyrmling": "Cría de dragón blanco",
    "Young White Dragon": "Dragón blanco joven",
    "Adult White Dragon": "Dragón blanco adulto",
    "Ancient White Dragon": "Dragón blanco anciano",
    "Wight": "Tumulario",
    "Will-o'-Wisp": "Fuego fatuo",
    "Winter Wolf": "Lobo invernal",
    "Worg": "Worg",
    "Wraith": "Aparición",
    "Wyvern": "Guiverno",
    "Xorn": "Xorn",
    "Ogre Zombie": "Zombi ogro",
    "Zombie": "Zombi",
}

# ============================================================
# SPELL NAME TRANSLATIONS
# ============================================================

SPELL_NAMES = {
    "Acid Splash": "Salpicadura de ácido",
    "Aid": "Ayuda",
    "Alter Self": "Alterar el propio ser",
    "Animate Dead": "Animar muertos",
    "Animate Objects": "Animar objetos",
    "Antimagic Field": "Campo antimagia",
    "Banishment": "Destierro",
    "Bestow Curse": "Lanzar maldición",
    "Blade Barrier": "Barrera de cuchillas",
    "Bless": "Bendecir",
    "Blindness/Deafness": "Ceguera/Sordera",
    "Blight": "Plaga",
    "Blur": "Borrosidad",
    "Burning Hands": "Manos ardientes",
    "Call Lightning": "Llamar al relámpago",
    "Calm Emotions": "Calmar emociones",
    "Chain Lightning": "Relámpago encadenado",
    "Charm Monster": "Embelesar monstruo",
    "Charm Person": "Embelesar persona",
    "Chill Touch": "Toque gélido",
    "Cloudkill": "Nube letal",
    "Cloud of Daggers": "Nube de dagas",
    "Color Spray": "Rociada de color",
    "Command": "Orden",
    "Commune": "Comunión",
    "Comprehend Languages": "Comprender idiomas",
    "Cone of Cold": "Cono de frío",
    "Confusion": "Confusión",
    "Conjure Animals": "Conjurar animales",
    "Conjure Celestial": "Conjurar celestial",
    "Conjure Elemental": "Conjurar elemental",
    "Conjure Fey": "Conjurar feérico",
    "Conjure Minor Elementals": "Conjurar elementales menores",
    "Conjure Woodland Beings": "Conjurar seres del bosque",
    "Contact Other Plane": "Contactar con otro plano",
    "Contagion": "Contagio",
    "Contingency": "Contingencia",
    "Control Weather": "Controlar el clima",
    "Control Water": "Controlar el agua",
    "Counterspell": "Contrahechizo",
    "Create Food and Water": "Crear comida y agua",
    "Create Undead": "Crear muerto viviente",
    "Creation": "Creación",
    "Cure Wounds": "Curar heridas",
    "Dancing Lights": "Luces danzantes",
    "Darkness": "Oscuridad",
    "Darkvision": "Visión en la oscuridad",
    "Daylight": "Luz diurna",
    "Death Ward": "Protección contra la muerte",
    "Detect Evil and Good": "Detectar el bien y el mal",
    "Detect Magic": "Detectar magia",
    "Detect Thoughts": "Detectar pensamientos",
    "Dimension Door": "Puerta dimensional",
    "Disguise Self": "Disfrazarse",
    "Disintegrate": "Desintegrar",
    "Dispel Evil and Good": "Disipar el bien y el mal",
    "Dispel Magic": "Disipar magia",
    "Divination": "Adivinación",
    "Divine Word": "Palabra divina",
    "Dominate Beast": "Dominar bestia",
    "Dominate Monster": "Dominar monstruo",
    "Dominate Person": "Dominar persona",
    "Dream": "Sueño",
    "Earthquake": "Terremoto",
    "Eldritch Blast": "Descarga sobrenatural",
    "Enhance Ability": "Mejorar característica",
    "Enlarge/Reduce": "Agrandar/Reducir",
    "Entangle": "Enmarañar",
    "Etherealness": "Forma etérea",
    "Eyebite": "Mirada maligna",
    "Fabricate": "Fabricar",
    "Faerie Fire": "Fuego feérico",
    "Feather Fall": "Caída de pluma",
    "Fear": "Miedo",
    "Feeblemind": "Mente débil",
    "Find Steed": "Encontrar corcel",
    "Finger of Death": "Dedo de la muerte",
    "Fire Bolt": "Descarga de fuego",
    "Fire Shield": "Escudo de fuego",
    "Fire Storm": "Tormenta de fuego",
    "Fireball": "Bola de fuego",
    "Flame Blade": "Espada flamígera",
    "Flame Strike": "Columna de fuego",
    "Flaming Sphere": "Esfera flamígera",
    "Flesh to Stone": "Carne a piedra",
    "Fly": "Volar",
    "Fog Cloud": "Nube de niebla",
    "Forbiddance": "Prohibición",
    "Forcecage": "Jaula de fuerza",
    "Foresight": "Previsión",
    "Freedom of Movement": "Libertad de movimiento",
    "Gate": "Portal",
    "Gaseous Form": "Forma gaseosa",
    "Geas": "Imposición",
    "Globe of Invulnerability": "Globo de invulnerabilidad",
    "Glyph of Warding": "Glifo de protección",
    "Grease": "Grasa",
    "Greater Invisibility": "Invisibilidad superior",
    "Greater Restoration": "Restauración superior",
    "Guardian of Faith": "Guardián de la fe",
    "Guiding Bolt": "Rayo guía",
    "Gust of Wind": "Ráfaga de viento",
    "Hallow": "Consagrar",
    "Harm": "Daño",
    "Haste": "Prisa",
    "Heal": "Sanar",
    "Healing Word": "Palabra de curación",
    "Heat Metal": "Calentar metal",
    "Heroes' Feast": "Festín de los héroes",
    "Hold Monster": "Retener monstruo",
    "Hold Person": "Retener persona",
    "Holy Aura": "Aura sagrada",
    "Hunter's Mark": "Marca del cazador",
    "Hypnotic Pattern": "Patrón hipnótico",
    "Ice Storm": "Tormenta de hielo",
    "Identify": "Identificar",
    "Imprisonment": "Aprisionamiento",
    "Incendiary Cloud": "Nube incendiaria",
    "Inflict Wounds": "Infligir heridas",
    "Insect Plague": "Plaga de insectos",
    "Invisibility": "Invisibilidad",
    "Jump": "Saltar",
    "Knock": "Llamar",
    "Legend Lore": "Leyendas e historias",
    "Lesser Restoration": "Restauración menor",
    "Levitate": "Levitar",
    "Light": "Luz",
    "Lightning Bolt": "Relámpago",
    "Locate Creature": "Localizar criatura",
    "Locate Object": "Localizar objeto",
    "Longstrider": "Zancada larga",
    "Mage Armor": "Armadura de mago",
    "Mage Hand": "Mano de mago",
    "Magic Circle": "Círculo mágico",
    "Magic Missile": "Proyectil mágico",
    "Magic Weapon": "Arma mágica",
    "Major Image": "Imagen mayor",
    "Mass Cure Wounds": "Curar heridas en masa",
    "Mass Heal": "Sanar en masa",
    "Mass Healing Word": "Palabra de curación en masa",
    "Mass Suggestion": "Sugestión en masa",
    "Maze": "Laberinto",
    "Meld into Stone": "Fundirse con la piedra",
    "Meteor Swarm": "Enjambre de meteoros",
    "Mind Blank": "Mente en blanco",
    "Minor Illusion": "Ilusión menor",
    "Mirage Arcane": "Espejismo arcano",
    "Mirror Image": "Imagen especular",
    "Misty Step": "Paso brumoso",
    "Modify Memory": "Modificar recuerdos",
    "Moonbeam": "Rayo lunar",
    "Nondetection": "Indetectable",
    "Pass Without Trace": "Pasar sin rastro",
    "Passwall": "Pasapared",
    "Phantasmal Force": "Fuerza fantasmal",
    "Phantasmal Killer": "Asesino fantasmal",
    "Plane Shift": "Cambiar de plano",
    "Planar Ally": "Aliado planar",
    "Plant Growth": "Crecimiento vegetal",
    "Poison Spray": "Rociada de veneno",
    "Polymorph": "Polimorfar",
    "Power Word Kill": "Palabra de poder: matar",
    "Power Word Stun": "Palabra de poder: aturdir",
    "Prayer of Healing": "Plegaria de curación",
    "Prestidigitation": "Prestidigitación",
    "Prismatic Spray": "Rociada prismática",
    "Prismatic Wall": "Muro prismático",
    "Produce Flame": "Producir llama",
    "Project Image": "Proyectar imagen",
    "Protection from Energy": "Protección contra la energía",
    "Protection from Evil and Good": "Protección contra el bien y el mal",
    "Protection from Poison": "Protección contra el veneno",
    "Raise Dead": "Revivir a los muertos",
    "Ray of Enfeeblement": "Rayo de debilitamiento",
    "Ray of Frost": "Rayo de escarcha",
    "Ray of Sickness": "Rayo de enfermedad",
    "Regenerate": "Regenerar",
    "Remove Curse": "Eliminar maldición",
    "Resurrection": "Resurrección",
    "Revivify": "Revivificar",
    "Sacred Flame": "Llama sagrada",
    "Sanctuary": "Santuario",
    "Scrying": "Escudriñar",
    "Searing Smite": "Castigo abrasador",
    "Shapechange": "Cambiar de forma",
    "Shatter": "Fragmentar",
    "Shield": "Escudo",
    "Shield of Faith": "Escudo de fe",
    "Shillelagh": "Garrote",
    "Shocking Grasp": "Agarre electrizante",
    "Silence": "Silencio",
    "Silent Image": "Imagen silenciosa",
    "Sleep": "Dormir",
    "Sleet Storm": "Tormenta de aguanieve",
    "Slow": "Lentitud",
    "Speak with Animals": "Hablar con los animales",
    "Speak with Dead": "Hablar con los muertos",
    "Speak with Plants": "Hablar con las plantas",
    "Spider Climb": "Trepar arañesca",
    "Spike Growth": "Crecimiento de púas",
    "Spirit Guardians": "Espíritus guardianes",
    "Spiritual Weapon": "Arma espiritual",
    "Stinking Cloud": "Nube apestosa",
    "Stoneskin": "Piel de piedra",
    "Storm of Vengeance": "Tormenta de venganza",
    "Suggestion": "Sugestión",
    "Sunbeam": "Rayo de sol",
    "Sunburst": "Estallido solar",
    "Symbol": "Símbolo",
    "Telekinesis": "Telequinesis",
    "Telepathy": "Telepatía",
    "Teleport": "Teletransporte",
    "Teleportation Circle": "Círculo de teletransporte",
    "Thaumaturgy": "Taumaturgia",
    "Thunderwave": "Onda atronadora",
    "Time Stop": "Detener el tiempo",
    "Tongues": "Lenguas",
    "True Polymorph": "Polimorfar verdadero",
    "True Resurrection": "Resurrección verdadera",
    "True Seeing": "Ver de verdad",
    "True Strike": "Golpe certero",
    "Unseen Servant": "Sirviente invisible",
    "Vampiric Touch": "Toque vampírico",
    "Wall of Fire": "Muro de fuego",
    "Wall of Force": "Muro de fuerza",
    "Wall of Ice": "Muro de hielo",
    "Wall of Stone": "Muro de piedra",
    "Wall of Thorns": "Muro de espinas",
    "Warding Bond": "Vínculo protector",
    "Water Breathing": "Respirar bajo el agua",
    "Water Walk": "Caminar sobre el agua",
    "Web": "Telaraña",
    "Weird": "Extraño",
    "Wind Walk": "Caminar por el viento",
    "Wind Wall": "Muro de viento",
    "Wish": "Deseo",
    "Witch Bolt": "Descarga de la bruja",
    "Word of Recall": "Palabra de regreso",
    "Zone of Truth": "Zona de verdad",
    "Wrathful Smite": "Castigo colérico",
    "Thunderous Smite": "Castigo atronador",
    "Branding Smite": "Castigo marcador",
    "Blinding Smite": "Castigo cegador",
    "Staggering Smite": "Castigo tambaleante",
    "Banishing Smite": "Castigo desterrador",
    "Hellish Rebuke": "Represalia infernal",
    "Hex": "Maldición",
    "Hunger of Hadar": "Hambre de Hadar",
    "Toll the Dead": "Tañido por los muertos",
    "Spare the Dying": "Salvar a los moribundos",
    "Resistance": "Resistencia",
    "Guidance": "Guía",
    "Druidcraft": "Habilidad druídica",
    "Vicious Mockery": "Mofa viciosa",
    "Mass Suggestion": "Sugestión en masa",
    "Irresistible Dance": "Danza irresistible",
    "Feign Death": "Fingir muerte",
    "Speak with Dead": "Hablar con los muertos",
    "Phantasmal Force": "Fuerza fantasmal",
    "Greater Invisibility": "Invisibilidad superior",
}

# ============================================================
# DISTANCE CONVERSION
# ============================================================

def ft_to_m(feet):
    """Convert feet to meters (Spanish format)."""
    m = feet * 0.3
    if m == int(m):
        return str(int(m))
    else:
        return f"{m:.1f}".replace('.', ',')

def convert_feet_simple(match):
    """Convert 'X ft.' to 'X m'."""
    feet = int(match.group(1))
    return f"{ft_to_m(feet)} m"

def convert_feet_range(match):
    """Convert 'X/Y ft.' to 'X/Y m'."""
    f1, f2 = int(match.group(1)), int(match.group(2))
    return f"{ft_to_m(f1)}/{ft_to_m(f2)} m"

def convert_foot_compound(match):
    """Convert 'X-foot' to 'X metros'."""
    feet = int(match.group(1))
    return f"{ft_to_m(feet)} metros"

def convert_feet_word(match):
    """Convert 'X feet' to 'X metros'."""
    feet = int(match.group(1))
    return f"{ft_to_m(feet)} metros"

def convert_feet_plus(match):
    """Convert 'X+ feet' to 'X+ metros'."""
    feet = int(match.group(1))
    return f"{ft_to_m(feet)}+ metros"

# ============================================================
# ORDERED REPLACEMENT RULES
# ============================================================

# Each rule is (pattern, replacement) applied with re.sub
# Order matters: more specific patterns MUST come before general ones

REPLACEMENTS = [
    # ── File-level titles ──
    (r'^# Animals$', '# Animales'),
    (r'^# Monsters A–Z$', '# Monstruos A–Z'),

    # ── Section headings ──
    (r'^(#{2,4}) Legendary Actions$', r'\1 Acciones legendarias'),
    (r'^(#{2,4}) Lair Actions$', r'\1 Acciones de guarida'),
    (r'^(#{2,4}) Bonus Actions$', r'\1 Acciones adicionales'),
    (r'^(#{2,4}) Reactions$', r'\1 Reacciones'),
    (r'^(#{2,4}) Actions$', r'\1 Acciones'),
    (r'^(#{2,4}) Traits$', r'\1 Rasgos'),

    # ── Stat block header lines ──
    (r'\*\*AC\*\*', '**CA**'),
    (r'\*\*HP\*\*', '**PG**'),
    (r'\*\*Speed\*\*', '**Velocidad**'),
    (r'\*\*Initiative\*\*', '**Iniciativa**'),

    # ── Info lines ──
    (r'\*\*Skills\*\*', '**Habilidades**'),
    (r'\*\*Senses\*\*', '**Sentidos**'),
    (r'\*\*Languages\*\*', '**Idiomas**'),
    (r'\*\*Resistances\*\*', '**Resistencias**'),
    (r'\*\*Immunities\*\*', '**Inmunidades**'),
    (r'\*\*Condition Immunities\*\*', '**Inmunidades a estados**'),
    (r'\*\*Gear\*\*', '**Equipo**'),
    (r'\*\*CR\*\*', '**VD**'),

    # ── XP/PB in CR line ──
    (r'\(XP ', '(PX '),
    (r'; PB \+', '; BC +'),
    (r'or (\d[\d,.]*) in lair', r'o \1 en guarida'),

    # ── Table headers ──
    (r'<th>SAVE</th>', '<th>SALV</th>'),
    (r'<strong>STR</strong>', '<strong>FUE</strong>'),
    (r'<strong>DEX</strong>', '<strong>DES</strong>'),
    (r'<strong>WIS</strong>', '<strong>SAB</strong>'),
    (r'<strong>CHA</strong>', '<strong>CAR</strong>'),
    # CON and INT stay the same

    # ── Attack lines ──
    (r'_Melee or Ranged Attack Roll:_', '_Tirada de ataque cuerpo a cuerpo o a distancia:_'),
    (r'_Melee Attack Roll:_', '_Tirada de ataque cuerpo a cuerpo:_'),
    (r'_Ranged Attack Roll:_', '_Tirada de ataque a distancia:_'),
    (r' _Hit:_ ', ' _Acierto:_ '),

    # ── Saving throw triggers ──
    (r'_Strength Saving Throw:_', '_Tirada de salvación de Fuerza:_'),
    (r'_Dexterity Saving Throw:_', '_Tirada de salvación de Destreza:_'),
    (r'_Constitution Saving Throw:_', '_Tirada de salvación de Constitución:_'),
    (r'_Intelligence Saving Throw:_', '_Tirada de salvación de Inteligencia:_'),
    (r'_Wisdom Saving Throw:_', '_Tirada de salvación de Sabiduría:_'),
    (r'_Charisma Saving Throw:_', '_Tirada de salvación de Carisma:_'),

    # ── Result keywords ──
    (r'_Failure or Success:_', '_Fallo o éxito:_'),
    (r'_Failure:_', '_Fallo:_'),
    (r'_Success:_', '_Éxito:_'),
    (r'_Trigger:_', '_Desencadenante:_'),
    (r'_Response:_', '_Respuesta:_'),
    (r'Half damage only\.', 'Solo la mitad de daño.'),
    (r'Half damage\.', 'La mitad de daño.'),
    (r'Half damage', 'la mitad de daño'),

    # ── Damage types (full phrase with "damage") ──
    (r'Bludgeoning damage', 'daño contundente'),
    (r'Piercing damage', 'daño perforante'),
    (r'Slashing damage', 'daño cortante'),
    (r'Fire damage', 'daño de fuego'),
    (r'Cold damage', 'daño de frío'),
    (r'Lightning damage', 'daño de relámpago'),
    (r'Thunder damage', 'daño de trueno'),
    (r'Acid damage', 'daño de ácido'),
    (r'Poison damage', 'daño de veneno'),
    (r'Necrotic damage', 'daño necrótico'),
    (r'Radiant damage', 'daño radiante'),
    (r'Psychic damage', 'daño psíquico'),
    (r'Force damage', 'daño de fuerza'),

    # ── Senses ──
    (r'Passive Perception', 'Percepción pasiva'),
    (r'Blindsight', 'Visión ciega'),
    (r'Truesight', 'Visión verdadera'),
    (r'Tremorsense', 'Sentido sísmico'),
    # Darkvision handled separately (also a spell)

    # ── Conditions (with "condition" / "conditions") ──
    (r'the Charmed condition', 'el estado de embelesado'),
    (r'the Frightened condition', 'el estado de asustado'),
    (r'the Grappled condition', 'el estado de agarrado'),
    (r'the Incapacitated condition', 'el estado de incapacitado'),
    (r'the Invisible condition', 'el estado de invisible'),
    (r'the Paralyzed condition', 'el estado de paralizado'),
    (r'the Petrified condition', 'el estado de petrificado'),
    (r'the Poisoned condition', 'el estado de envenenado'),
    (r'the Prone condition', 'el estado de derribado'),
    (r'the Restrained condition', 'el estado de apresado'),
    (r'the Stunned condition', 'el estado de aturdido'),
    (r'the Unconscious condition', 'el estado de inconsciente'),
    (r'the Blinded condition', 'el estado de cegado'),
    (r'the Deafened condition', 'el estado de ensordecido'),
    (r'the Blinded and Restrained conditions', 'los estados de cegado y apresado'),
    (r'the Blinded and Poisoned conditions', 'los estados de cegado y envenenado'),
    (r'the Charmed and Frightened conditions', 'los estados de embelesado y asustado'),
    (r'the Deafened and Frightened conditions', 'los estados de ensordecido y asustado'),

    # Conditions standalone (for immunity/resistance lines, text references)
    # These need to be context-sensitive. Applied after "condition" versions above.
    # In Immunities/Resistances lines, conditions appear after ";"

    # ── Condition words (used in immunity lines after ; and in descriptions) ──
    # These are handled more carefully in the line processor below

    # ── Common attack/action names ──
    (r'\*\*_Multiattack\._\*\*', '**_Multiataque._**'),
    (r'\*\*_Bite\._\*\*', '**_Mordisco._**'),
    (r'\*\*_Bites\._\*\*', '**_Mordiscos._**'),
    (r'\*\*_Claw\._\*\*', '**_Garra._**'),
    (r'\*\*_Claws\._\*\*', '**_Garras._**'),
    (r'\*\*_Tail\._\*\*', '**_Cola._**'),
    (r'\*\*_Slam\._\*\*', '**_Golpe._**'),
    (r'\*\*_Fist\._\*\*', '**_Puño._**'),
    (r'\*\*_Gore\._\*\*', '**_Cornada._**'),
    (r'\*\*_Hoof\._\*\*', '**_Casco._**'),
    (r'\*\*_Hooves\._\*\*', '**_Cascos._**'),
    (r'\*\*_Talons\._\*\*', '**_Garras._**'),
    (r'\*\*_Tentacle\._\*\*', '**_Tentáculo._**'),
    (r'\*\*_Tentacles\._\*\*', '**_Tentáculos._**'),
    (r'\*\*_Scratch\._\*\*', '**_Arañazo._**'),
    (r'\*\*_Rend\._\*\*', '**_Desgarrar._**'),
    (r'\*\*_Constrict\._\*\*', '**_Constricción._**'),
    (r'\*\*_Sting\._\*\*', '**_Aguijón._**'),
    (r'\*\*_Tusk\._\*\*', '**_Colmillo._**'),
    (r'\*\*_Tusks\._\*\*', '**_Colmillos._**'),
    (r'\*\*_Beak\._\*\*', '**_Pico._**'),
    (r'\*\*_Horn\._\*\*', '**_Cuerno._**'),
    (r'\*\*_Horns\._\*\*', '**_Cuernos._**'),
    (r'\*\*_Stomp\._\*\*', '**_Pisotón._**'),
    (r'\*\*_Web\._\*\*', '**_Telaraña._**'),

    # ── Common trait names ──
    (r'\*\*_Amphibious\._\*\*', '**_Anfibio._**'),
    (r'\*\*_Pack Tactics\._\*\*', '**_Tácticas de grupo._**'),
    (r'\*\*_Spider Climb\._\*\*', '**_Trepar arañesca._**'),
    (r'\*\*_Web Walker\._\*\*', '**_Caminar por telarañas._**'),
    (r'\*\*_Keen Hearing and Sight\._\*\*', '**_Oído y vista agudos._**'),
    (r'\*\*_Keen Hearing and Smell\._\*\*', '**_Oído y olfato agudos._**'),
    (r'\*\*_Keen Sight and Smell\._\*\*', '**_Vista y olfato agudos._**'),
    (r'\*\*_Keen Hearing\._\*\*', '**_Oído agudo._**'),
    (r'\*\*_Keen Smell\._\*\*', '**_Olfato agudo._**'),
    (r'\*\*_Keen Sight\._\*\*', '**_Vista aguda._**'),
    (r'\*\*_Echolocation\._\*\*', '**_Ecolocalización._**'),
    (r'\*\*_Flyby\._\*\*', '**_Vuelo rasante._**'),
    (r'\*\*_Hold Breath\._\*\*', '**_Contener la respiración._**'),
    (r'\*\*_Charge\._\*\*', '**_Carga._**'),
    (r'\*\*_Swarm\._\*\*', '**_Enjambre._**'),
    (r'\*\*_Magic Resistance\._\*\*', '**_Resistencia a la magia._**'),
    (r'\*\*_Legendary Resistance', '**_Resistencia legendaria'),
    (r'\*\*_Siege Monster\._\*\*', '**_Monstruo de asedio._**'),
    (r'\*\*_Incorporeal Movement\._\*\*', '**_Movimiento incorpóreo._**'),
    (r'\*\*_Sunlight Sensitivity\._\*\*', '**_Sensibilidad a la luz solar._**'),
    (r'\*\*_Undead Fortitude\._\*\*', '**_Entereza de muerto viviente._**'),
    (r'\*\*_Death Throes\._\*\*', '**_Agonía mortal._**'),
    (r'\*\*_Fire Aura\._\*\*', '**_Aura de fuego._**'),
    (r'\*\*_Illumination\._\*\*', '**_Iluminación._**'),
    (r'\*\*_Regeneration\._\*\*', '**_Regeneración._**'),
    (r'\*\*_Shapechanger\._\*\*', '**_Cambiaformas._**'),
    (r'\*\*_Spellcasting\._\*\*', '**_Lanzamiento de conjuros._**'),
    (r'\*\*_Innate Spellcasting\._\*\*', '**_Lanzamiento de conjuros innato._**'),
    (r'\*\*_Air Form\._\*\*', '**_Forma de aire._**'),
    (r'\*\*_Water Form\._\*\*', '**_Forma de agua._**'),
    (r'\*\*_Earth Glide\._\*\*', '**_Deslizamiento terrestre._**'),
    (r'\*\*_Treasure Sense\._\*\*', '**_Sentido del tesoro._**'),
    (r'\*\*_Probing Telepathy\._\*\*', '**_Telepatía indagadora._**'),
    (r'\*\*_Mucus Cloud\._\*\*', '**_Nube de mucosidad._**'),
    (r'\*\*_Eldritch Restoration\._\*\*', '**_Restauración sobrenatural._**'),
    (r'\*\*_Reflective Carapace\._\*\*', '**_Caparazón reflectante._**'),
    (r'\*\*_Bloodied Frenzy\._\*\*', '**_Frenesí ensangrentado._**'),
    (r'\*\*_Vampiric Connection\._\*\*', '**_Conexión vampírica._**'),
    (r'\*\*_Vampire Weakness\._\*\*', '**_Debilidad vampírica._**'),
    (r'\*\*_Forbiddance\._\*\*', '**_Prohibición._**'),
    (r'\*\*_Running Water\._\*\*', '**_Agua corriente._**'),
    (r'\*\*_Stake to the Heart\._\*\*', '**_Estaca en el corazón._**'),
    (r'\*\*_Sunlight\._\*\*', '**_Luz solar._**'),
    (r'\*\*_Spirit Jar\._\*\*', '**_Receptáculo espiritual._**'),
    (r'\*\*_Incubus Form\._\*\*', '**_Forma de íncubo._**'),

    # ── Common bonus action / special action names ──
    (r'\*\*_Teleport\._\*\*', '**_Teletransporte._**'),
    (r'\*\*_Shape-Shift\._\*\*', '**_Cambiar de forma._**'),
    (r'\*\*_Deathless Agility\._\*\*', '**_Agilidad eterna._**'),
    (r'\*\*_Protective Magic', '**_Magia protectora'),

    # ── Reach / Range ──
    (r', reach ', ', alcance '),
    (r', range ', ', alcance '),

    # ── Skill names ──
    (r'Acrobatics', 'Acrobacias'),
    (r'Animal Handling', 'Trato con animales'),
    (r'Arcana', 'Arcanos'),
    (r'Athletics', 'Atletismo'),
    (r'Deception', 'Engaño'),
    (r'History', 'Historia'),
    (r'Insight', 'Perspicacia'),
    (r'Intimidation', 'Intimidación'),
    (r'Investigation', 'Investigación'),
    (r'Medicine', 'Medicina'),
    (r'Nature', 'Naturaleza'),
    (r'Perception', 'Percepción'),
    (r'Performance', 'Interpretación'),
    (r'Persuasion', 'Persuasión'),
    (r'Religion', 'Religión'),
    (r'Sleight of Hand', 'Juego de manos'),
    (r'Stealth', 'Sigilo'),
    (r'Survival', 'Supervivencia'),

    # ── Language names ──
    (r'\bAbyssal\b', 'Abisal'),
    (r'\bCelestial\b', 'Celestial'),
    (r'\bDraconic\b', 'Dracónico'),
    (r'\bDeep Speech\b', 'Habla profunda'),
    (r'\bPrimordial\b', 'Primordial'),
    (r'\bSylvan\b', 'Silvano'),
    (r'\bUndercommon\b', 'Infracomún'),
    (r'\bEarthquake\b', 'Terremoto'),
    (r'Understands ', 'Entiende '),
    (r"but can't speak", 'pero no puede hablar'),
    (r'\btelepathy\b', 'telepatía'),

    # ── Common descriptive phrases ──
    (r'can breathe air and water', 'puede respirar aire y agua'),
    (r'has Advantage on', 'tiene ventaja en'),
    (r'has Disadvantage on', 'tiene desventaja en'),
    (r'Advantage on', 'ventaja en'),
    (r'Disadvantage on', 'desventaja en'),
    (r'saving throws against spells and other magical effects', 'tiradas de salvación contra conjuros y otros efectos mágicos'),
    (r'a saving throw', 'una tirada de salvación'),
    (r'saving throw', 'tirada de salvación'),
    (r'an ability check', 'una prueba de característica'),
    (r'ability checks', 'pruebas de característica'),
    (r'ability check', 'prueba de característica'),
    (r'attack rolls', 'tiradas de ataque'),
    (r'attack roll', 'tirada de ataque'),
    (r"it can choose to succeed instead", 'puede elegir tener éxito en su lugar'),
    (r'fails a tirada de salvación', 'falla una tirada de salvación'),
    (r'Hit Point maximum', 'máximo de puntos de golpe'),
    (r'Hit Points', 'puntos de golpe'),
    (r'Hit Point', 'punto de golpe'),
    (r'Temporary puntos de golpe', 'puntos de golpe temporales'),
    (r"can't regain", 'no puede recuperar'),
    (r'Bright Light', 'luz brillante'),
    (r'Dim Light', 'luz tenue'),
    (r'Total Cover', 'cobertura total'),
    (r'Critical Hit', 'golpe crítico'),
    (r'Difficult Terrain', 'terreno difícil'),
    (r'(\d+)-foot Emanation', lambda m: f'emanación de {ft_to_m(int(m.group(1)))} metros'),
    (r'(\d+)-foot-long, (\d+)-foot-wide Line', lambda m: f'línea de {ft_to_m(int(m.group(1)))} metros de largo y {ft_to_m(int(m.group(2)))} metros de ancho'),
    (r'(\d+)-foot Cone', lambda m: f'cono de {ft_to_m(int(m.group(1)))} metros'),
    (r'(\d+)-foot Line', lambda m: f'línea de {ft_to_m(int(m.group(1)))} metros'),
    (r'(\d+)-foot radius', lambda m: f'radio de {ft_to_m(int(m.group(1)))} metros'),
    (r'(\d+)-foot', convert_foot_compound),

    # ── Speed movement types ──
    (r'\bFly\b', 'volar'),
    (r'\bSwim\b', 'nadar'),
    (r'\bClimb\b', 'trepar'),
    (r'\bBurrow\b', 'excavar'),
    (r'\(hover\)', '(planear)'),

    # ── Escape DC ──
    (r'\(escape DC (\d+)\)', r'(CD de escape \1)'),

    # ── Recharge ──
    (r'\(Recharge (\d+)[–-](\d+)\)', r'(recarga \1–\2)'),
    (r'\(Recharge (\d+)\)', r'(recarga \1)'),

    # ── Per day ──
    (r'(\d+)/Day', r'\1/día'),

    # ── Spellcasting phrases ──
    (r'casts one of the following spells', 'lanza uno de los siguientes conjuros'),
    (r'using Intelligence as the spellcasting ability', 'usando Inteligencia como característica de lanzamiento de conjuros'),
    (r'using Wisdom as the spellcasting ability', 'usando Sabiduría como característica de lanzamiento de conjuros'),
    (r'using Charisma as the spellcasting ability', 'usando Carisma como característica de lanzamiento de conjuros'),
    (r'using the same spellcasting ability as Lanzamiento de conjuros', 'usando la misma característica de lanzamiento de conjuros que Lanzamiento de conjuros'),
    (r'spell save DC', 'CD de salvación de conjuros'),
    (r'requiring no spell components', 'sin necesitar componentes de conjuro'),
    (r'included in AC', 'incluido en CA'),
    (r'\bAt Will:\b', 'A voluntad:'),
    (r'(\d+)/día Each:', r'\1/día cada uno:'),
    (r' Each\b', ' cada uno'),

    # ── Legendary Actions intro ──
    (r'Legendary Action Uses: (\d+)', r'Usos de acción legendaria: \1'),
    (r'in Lair\b', 'en guarida'),
    (r"Immediately after another creature's turn", 'Inmediatamente después del turno de otra criatura'),
    (r'can expend a use to take one of the following actions', 'puede gastar un uso para realizar una de las siguientes acciones'),
    (r'regains all expended uses at the start of each of its turns', 'recupera todos los usos gastados al inicio de cada uno de sus turnos'),

    # ── Common text patterns ──
    (r"the target can't take Reacciones", 'el objetivo no puede usar reacciones'),
    (r"the target can't take Reactions", 'el objetivo no puede usar reacciones'),
    (r"can't take Reactions", 'no puede usar reacciones'),
    (r"can't take this action again", 'no puede realizar esta acción de nuevo'),
    (r'until the start of', 'hasta el inicio de'),
    (r"the (\w+)'s next turn", r'el siguiente turno del \1'),
    (r'at the start of each of its turns', 'al inicio de cada uno de sus turnos'),
    (r'at the end of each of its turns', 'al final de cada uno de sus turnos'),
    (r'at the end of every', 'al final de cada'),
    (r'deals double damage to objects and structures', 'inflige el doble de daño a objetos y estructuras'),
    (r'or smaller creature', 'o más pequeña'),
    (r'or smaller', 'o más pequeño/a'),
    (r"the swarm can occupy another creature's space and vice versa", 'el enjambre puede ocupar el espacio de otra criatura y viceversa'),
    (r"the swarm can move through any opening large enough for a Tiny", 'el enjambre puede moverse a través de cualquier apertura lo suficientemente grande para un/a'),
    (r'the swarm is Ensangrentado', 'el enjambre está ensangrentado'),
    (r'the swarm is Bloodied', 'el enjambre está ensangrentado'),
    (r'\bBloodied\b', 'Ensangrentado'),
    (r'\bStable\b', 'Estable'),
    (r'is Charmed', 'está embelesado/a'),
    (r'is Grappled', 'está agarrado/a'),
    (r'is Incapacitated', 'está incapacitado/a'),
    (r'is Restrained', 'está apresado/a'),
    (r'\bis pushed\b', 'es empujado/a'),
    (r'\bis pulled\b', 'es atraído/a'),
    (r'the target is a ', 'el objetivo es una criatura '),
    (r'the (\w+) makes? two', r'el/la \1 realiza dos'),
    (r'the (\w+) makes? three', r'el/la \1 realiza tres'),
    (r'the (\w+) makes? one', r'el/la \1 realiza un/una'),
    (r'one creature the (\w+) can see within', r'una criatura que el/la \1 pueda ver a'),
    (r'one creature within', 'una criatura a'),
    (r'each creature in', 'cada criatura en'),
    (r'each creature of', 'cada criatura a elección de'),
    (r'each creature within', 'cada criatura a'),
    (r'can see within', 'pueda ver a'),
    (r'within (\d+)', r'a \1'),
    (r'originating from', 'con origen en'),
    (r'it can see', 'pueda ver'),
    (r'\ban unoccupied space\b', 'un espacio desocupado'),
    (r'including along ceilings', 'incluyendo techos'),
    (r'without needing to make', 'sin necesidad de realizar'),
    (r'can climb difficult surfaces', 'puede trepar superficies difíciles'),

    # ── Equipment/gear translations ──
    (r'\bComponent Pouch\b', 'Bolsa de componentes'),
    (r'\bHide Armor\b', 'Armadura de pieles'),
    (r'\bGreataxe\b', 'Gran hacha'),
    (r'\bLongbow\b', 'Arco largo'),
    (r'\bShortsword\b', 'Espada corta'),
    (r'\bLongsword\b', 'Espada larga'),
    (r'\bDaggers\b', 'Dagas'),
    (r'\bDagger\b', 'Daga'),
    (r'\bWand\b', 'Varita'),
    (r'\bScale Mail\b', 'Cota de escamas'),
    (r'\bChain Mail\b', 'Cota de mallas'),
    (r'\bChain Shirt\b', 'Camisa de mallas'),
    (r'\bPlate Armor\b', 'Armadura de placas'),
    (r'\bStudded Leather\b', 'Cuero tachonado'),
    (r'\bLeather Armor\b', 'Armadura de cuero'),
    (r'\bHeavy Crossbow\b', 'Ballesta pesada'),
    (r'\bLight Crossbow\b', 'Ballesta ligera'),
    (r'\bHandaxe\b', 'Hacha de mano'),
    (r'\bJavelin\b', 'Jabalina'),
    (r'\bJavelins\b', 'Jabalinas'),
    (r'\bMaul\b', 'Mazo'),
    (r'\bMorningstar\b', 'Lucero del alba'),
    (r'\bGlaive\b', 'Guja'),
    (r'\bHalberd\b', 'Alabarda'),
    (r'\bGreatsword\b', 'Espada larga a dos manos'),
    (r'\bScimitar\b', 'Cimitarra'),
    (r'\bShortbow\b', 'Arco corto'),
    (r'\bSpear\b', 'Lanza'),
    (r'\bSpears\b', 'Lanzas'),
    (r'\bTrident\b', 'Tridente'),
    (r'\bQuarterstaff\b', 'Bastón'),
    (r'\bPike\b', 'Pica'),
    (r'\bFlail\b', 'Mangual'),
    (r'\bShield\b(?! \()', 'Escudo'),
    (r'\bBreastplate\b', 'Coraza'),
    (r'\bSplint\b', 'Cota de bandas'),

    # ── Misc language translations ──
    (r'\bCommon\b', 'Común'),
    (r'\bGiant\b(?!e)', 'Gigante'),
    (r'\bGoblin\b', 'Goblin'),
    (r'\bElvish\b', 'Élfico'),
    (r'\bDwarvish\b', 'Enano'),
    (r'\bInfernal\b', 'Infernal'),
    (r'\bGnomish\b', 'Gnómico'),
    (r'\bHalfling\b', 'Mediano'),
    (r'\bOrc\b', 'Orco'),
    (r'\bDruidic\b', 'Druídico'),
    (r'\bAll\b', 'Todos'),
    (r'\bNone\b', 'Ninguno'),
    (r'plus one other language', 'más un idioma adicional'),
    (r'plus two other languages', 'más dos idiomas adicionales'),
    (r'plus three other languages', 'más tres idiomas adicionales'),
    (r'plus (\d+) other languages', r'más \1 idiomas adicionales'),

    # ── Distance conversions (MUST come near last) ──
    (r'(\d+)/(\d+) ft\.', convert_feet_range),
    (r'(\d+)\+ feet', convert_feet_plus),
    (r'(\d+) feet', convert_feet_word),
    (r'(\d+) ft\.', convert_feet_simple),
    # Miles
    (r'(\d+) miles?', lambda m: f'{int(m.group(1)) * 1.6:.0f} km' if int(m.group(1)) * 1.6 == int(int(m.group(1)) * 1.6) else f"{int(m.group(1)) * 1.6:.1f}".replace('.', ',') + ' km'),
    (r'1 inch', '2,5 cm'),
]


# ============================================================
# ALIGNMENT AND CREATURE TYPE TRANSLATION
# ============================================================

SIZES = {
    "Tiny": "Diminuta",
    "Small": "Pequeña",
    "Medium": "Mediana",
    "Large": "Grande",
    "Huge": "Enorme",
    "Gargantuan": "Gargantuesca",
}

CREATURE_TYPES = {
    "Beast": "Bestia",
    "Aberration": "Aberración",
    "Celestial": "Celestial",
    "Construct": "Autómata",
    "Dragon": "Dragón",
    "Elemental": "Elemental",
    "Fey": "Feérico",
    "Fiend": "Infernal",
    "Giant": "Gigante",
    "Humanoid": "Humanoide",
    "Monstrosity": "Monstruosidad",
    "Ooze": "Cieno",
    "Plant": "Planta",
    "Undead": "Muerto viviente",
}

SUBTYPES = {
    "Dinosaur": "Dinosaurio",
    "Chromatic": "Cromático",
    "Metallic": "Metálico",
    "Demon": "Demonio",
    "Devil": "Diablo",
    "Shapechanger": "Cambiaformas",
    "Titan": "Titán",
    "Wizard": "Mago",
    "Cleric": "Clérigo",
    "Druid": "Druida",
    "Angel": "Ángel",
    "Gnoll": "Gnoll",
    "Goblinoid": "Goblinoide",
    "Sahuagin": "Sahuagin",
    "Merfolk": "Merfolk",
    "Kobold": "Kobold",
    "Lycanthrope": "Licántropo",
    "Orc": "Orco",
    "Yuan-ti": "Yuan-ti",
}

ALIGNMENTS = {
    "Unaligned": "Sin alineamiento",
    "Lawful Good": "Legal bueno",
    "Lawful Neutral": "Legal neutral",
    "Lawful Evil": "Legal malvado",
    "Neutral Good": "Neutral bueno",
    "Neutral Evil": "Neutral malvado",
    "Chaotic Good": "Caótico bueno",
    "Chaotic Neutral": "Caótico neutral",
    "Chaotic Evil": "Caótico malvado",
    "Neutral": "Neutral",
    "Any Alignment": "Cualquier alineamiento",
    "Any Non-Good Alignment": "Cualquier alineamiento no bueno",
    "Any Non-Lawful Alignment": "Cualquier alineamiento no legal",
    "Any Evil Alignment": "Cualquier alineamiento malvado",
    "Any Chaotic Alignment": "Cualquier alineamiento caótico",
}

# Conditions for immunity/resistance lines
CONDITION_WORDS = {
    "Charmed": "Embelesado",
    "Frightened": "Asustado",
    "Grappled": "Agarrado",
    "Incapacitated": "Incapacitado",
    "Invisible": "Invisible",
    "Paralyzed": "Paralizado",
    "Petrified": "Petrificado",
    "Poisoned": "Envenenado",
    "Prone": "Derribado",
    "Restrained": "Apresado",
    "Stunned": "Aturdido",
    "Unconscious": "Inconsciente",
    "Blinded": "Cegado",
    "Deafened": "Ensordecido",
    "Exhaustion": "Cansancio",
}

DAMAGE_TYPE_WORDS = {
    "Bludgeoning": "Contundente",
    "Piercing": "Perforante",
    "Slashing": "Cortante",
    "Fire": "Fuego",
    "Cold": "Frío",
    "Lightning": "Relámpago",
    "Thunder": "Trueno",
    "Acid": "Ácido",
    "Poison": "Veneno",
    "Necrotic": "Necrótico",
    "Radiant": "Radiante",
    "Psychic": "Psíquico",
    "Force": "Fuerza",
}


def translate_type_line(line):
    """Translate the creature type/alignment italic line."""
    # Match pattern: _Size Type (Subtype), Alignment_
    # or: _Size Swarm of Size Types, Alignment_
    # or: _Medium or Small Humanoid, Alignment_
    
    if not (line.startswith('_') and line.endswith('_')):
        return line
    
    inner = line[1:-1]  # Remove leading/trailing underscores
    
    # Handle "Medium or Small" pattern
    inner = re.sub(r'Medium or Small', 'Mediana o pequeña', inner)
    
    # Handle "Large Swarm of Tiny Beasts"
    swarm_match = re.match(r'(\w+) Swarm of (\w+) (\w+)s', inner)
    if swarm_match:
        size1 = SIZES.get(swarm_match.group(1), swarm_match.group(1))
        size2 = SIZES.get(swarm_match.group(2), swarm_match.group(2))
        ctype = CREATURE_TYPES.get(swarm_match.group(3), swarm_match.group(3))
        inner = re.sub(
            r'(\w+) Swarm of (\w+) (\w+)s',
            f'Enjambre {size1} de {ctype}s {size2}s'.replace('Bestias', 'bestias'),
            inner
        )
    
    # Translate sizes
    for en, es in SIZES.items():
        inner = re.sub(rf'\b{en}\b', es, inner)
    
    # Translate creature types
    for en, es in CREATURE_TYPES.items():
        inner = re.sub(rf'\b{en}\b', es, inner)
    
    # Translate subtypes in parentheses
    for en, es in SUBTYPES.items():
        inner = re.sub(rf'\b{en}\b', es, inner)
    
    # Translate alignments (do longer ones first)
    for en, es in sorted(ALIGNMENTS.items(), key=lambda x: -len(x[0])):
        inner = inner.replace(en, es)
    
    return f'_{inner}_'


def translate_immunity_resistance_line(line):
    """Translate immunity/resistance lines with damage types and conditions."""
    # These lines have format: **Immunities** Type1, Type2; Cond1, Cond2<br>
    # or **Resistances** Type1, Type2<br>
    
    # Split on semicolon if present (damage types ; conditions)
    parts = line.split(';')
    
    result_parts = []
    for i, part in enumerate(parts):
        # First part has damage types, subsequent parts have conditions
        # But sometimes conditions and damage types are mixed
        # The convention is: damage types before ;, conditions after ;
        
        words = part
        if i == 0:
            # Translate damage type words
            for en, es in DAMAGE_TYPE_WORDS.items():
                words = re.sub(rf'\b{en}\b', es, words)
        
        # Translate condition words (can appear in any part)
        for en, es in CONDITION_WORDS.items():
            words = re.sub(rf'\b{en}\b', es, words)
        
        # Also translate damage types in later parts (some lines mix them)
        if i > 0:
            for en, es in DAMAGE_TYPE_WORDS.items():
                words = re.sub(rf'\b{en}\b', es, words)
        
        result_parts.append(words)
    
    return ';'.join(result_parts)


def translate_spell_names(line):
    """Translate spell names in italicized references."""
    # Spell names appear as _Spell Name_ or _Spell Name,_ in spellcasting lines
    for en, es in sorted(SPELL_NAMES.items(), key=lambda x: -len(x[0])):
        # Replace in italic context
        line = line.replace(f'_{en}_', f'_{es}_')
        line = line.replace(f'_{en},', f'_{es},')
        line = line.replace(f'_{en} ', f'_{es} ')
        # Also handle in non-italic context (e.g., "a Magic Missile spell")
        line = re.sub(rf'\b{re.escape(en)}\b', es, line)
    return line


def translate_darkvision(line):
    """Translate Darkvision but not as a spell reference."""
    # In senses line: Darkvision X ft. → Visión en la oscuridad X m
    line = re.sub(r'Darkvision', 'Visión en la oscuridad', line)
    return line


# ============================================================
# MAIN TRANSLATION FUNCTION
# ============================================================

def translate_line(line, name_dict):
    """Translate a single line applying all rules."""
    original = line
    
    # Skip empty lines and HTML structure lines that don't need translation
    stripped = line.strip()
    if not stripped:
        return line
    
    # Preserve pure HTML structure
    if stripped in ('<table>', '</table>', '<thead>', '</thead>',
                    '<tbody>', '</tbody>', '<tr>', '</tr>',
                    '<td>', '</td>', '<th>', '</th>', '<hr>'):
        return line
    
    # ── Translate creature name headings ──
    heading_match = re.match(r'^(#{1,4}) (.+)$', line)
    if heading_match:
        prefix = heading_match.group(1)
        name = heading_match.group(2)
        if name in name_dict:
            return f'{prefix} {name_dict[name]}'
        # Also check in MONSTER_NAMES for the monsters file
        if name in MONSTER_NAMES:
            return f'{prefix} {MONSTER_NAMES[name]}'
        if name in ANIMAL_NAMES:
            return f'{prefix} {ANIMAL_NAMES[name]}'
    
    # ── Translate creature type/alignment line ──
    if stripped.startswith('_') and stripped.endswith('_') and not stripped.startswith('_Melee') and not stripped.startswith('_Ranged') and not stripped.startswith('_Strength') and not stripped.startswith('_Dexterity') and not stripped.startswith('_Constitution') and not stripped.startswith('_Intelligence') and not stripped.startswith('_Wisdom') and not stripped.startswith('_Charisma') and not stripped.startswith('_Hit') and not stripped.startswith('_Failure') and not stripped.startswith('_Success') and not stripped.startswith('_Trigger'):
        # Check if it's a type line (contains size + creature type)
        is_type_line = any(s in stripped for s in SIZES.keys()) and any(t in stripped for t in CREATURE_TYPES.keys())
        is_type_line = is_type_line or 'Swarm of' in stripped
        if is_type_line:
            line = translate_type_line(stripped)
    
    # ── Translate Darkvision in senses context ──
    if '**Sentidos**' in line or '**Senses**' in line or 'Darkvision' in line:
        line = translate_darkvision(line)
    
    # ── Translate immunity/resistance lines ──
    if any(x in line for x in ['**Inmunidades**', '**Immunities**', '**Resistencias**', '**Resistances**']):
        line = translate_immunity_resistance_line(line)
    
    # ── Apply ordered replacements ──
    for pattern, repl in REPLACEMENTS:
        if callable(repl):
            line = re.sub(pattern, repl, line)
        else:
            line = re.sub(pattern, repl, line)
    
    # ── Translate spell names ──
    if '_' in line and any(s in line for s in ['spell', 'conjuro', 'casts', 'lanza', 'Lanzamiento', 'Spellcasting', 'At Will', 'A voluntad', '/día', 'Misty', 'Counterspell', 'Contrahechizo', 'Shield', 'Escudo', 'Fear', 'Miedo']):
        line = translate_spell_names(line)
    # Also check for spell names in trait text that references spells
    if re.search(r'_[A-Z][a-z]', line):
        line = translate_spell_names(line)
    
    # ── Language line: translate "Common" in language context ──
    # (handled in replacements)
    
    return line


def translate_file(input_path, output_path, name_dict):
    """Translate an entire file."""
    with open(input_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    translated = []
    for line in lines:
        # Preserve line endings
        stripped = line.rstrip('\n')
        translated_line = translate_line(stripped, name_dict)
        translated.append(translated_line + '\n')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.writelines(translated)
    
    print(f"Translated {len(lines)} lines: {input_path} → {output_path}")


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == '__main__':
    base_in = '/home/seba/Documents/dnd-5e-srd-markdown'
    base_out = '/home/seba/Documents/dnd-5e-srd-es'
    
    # Translate animals.md
    translate_file(
        f'{base_in}/animals.md',
        f'{base_out}/animals.md',
        ANIMAL_NAMES
    )
    
    # Translate monsters-A-Z.md
    translate_file(
        f'{base_in}/monsters-A-Z.md',
        f'{base_out}/monsters-A-Z.md',
        MONSTER_NAMES
    )
    
    print("Done!")
