# Cast a Brainrot — Creature Bible

**Status:** Approved implementation reference  
**Roster:** 60 zone creatures plus 5 secrets (65 total). The zone counts requested sum to 60; the five explicitly additional secret creatures are listed separately.  
**Originality:** All names, traits, and designs below are newly authored for this game. They avoid existing meme characters, brands, and borrowed catchphrases.

## Shared design and balance rules

- Every creature combines an animal with an everyday object or an absurd, harmless trait. Silhouettes are chunky and readable on mobile.
- Each visual description below is exactly 15 words and names its shape, two or three colors, and an exaggerated feature.
- Each table's section heading supplies the `Zone` field; Secret entries use `Zone = "Any"`.
- `Weight` is the server-side base weight within that creature's zone pool. Weights are shared by rarity: Common 100, Uncommon 35, Rare 12, Epic 4, Legendary 1, Mythic 0.25.
- Every zone creature's catch chance is `99.5% × Weight / total zone weight`. Secrets use a separate server roll: 0.5% total, split evenly across five entries, for about 0.1% per secret per catch.
- Difficulty maps through one shared formula: `ZoneHalf = 0.18 - 0.012 × (Difficulty - 1)` and `Speed = 0.62 + 0.14 × (Difficulty - 1)`. Values are clamped to `ZoneHalf 0.06–0.18` and `Speed 0.62–1.88`.
- `ModelName` is the exact model key used by the game. Size ranges are kilograms; sell value is the unmodified base value before size or mutation multipliers.

## Pond — 10 creatures

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| pond_puddle_pocketsnail | Puddle Pocketsnail | Common | This snail stores raindrops in its shell and forgets where it put them. | Round teal snail with blue shell, orange foot, and enormous pocket stitched across its back. | “Found it… wait, where?”; soft plip | 0.2–1.4 | 5 | 1 | 100 | PuddlePocketsnail |
| pond_biscuit_beetlefish | Biscuit Beetlefish | Common | It swims by crumbling crumbs and claims every snack is bait. | Oval green fish with tan biscuit armor, cream spots, and comically oversized crunchy shell plates. | “Crumb and go!”; tiny crunch | 0.3–1.8 | 6 | 1 | 100 | BiscuitBeetlefish |
| pond_teacup_tadpole | Teacup Tadpole | Common | It carries its own cup and still asks the pond for refills. | Tiny round lime tadpole with pink teacup belly, long blue tail, and an oversized handle. | “Sip-sip, splash!”; kettle squeak | 0.1–0.9 | 6 | 2 | 100 | TeacupTadpole |
| pond_buttonback_guppy | Buttonback Guppy | Common | Its button collection is impressive, although none of them open anything. | Pebble-shaped yellow guppy with teal button scales, coral fins, and one giant mismatched shiny button. | “Button up!”; pop-pop | 0.2–1.3 | 7 | 2 | 100 | ButtonbackGuppy |
| pond_waffle_wobble_carp | Wobble Waffle Carp | Common | It wiggles so much that breakfast seems to wobble with it. | Plump orange carp with golden waffle grid, green fins, and an absurdly bouncy square body. | “Wobble brunch!”; bubbly wobble | 0.5–2.2 | 8 | 2 | 100 | WobbleWaffleCarp |
| pond_mittens_minnow | Mittens Minnow | Uncommon | It wears two mittens and insists they make it a better swimmer. | Slim aqua minnow with red mitten fins, cream belly, and two oversized fuzzy hand-shaped paddles. | “Warm hands, cold pond!”; muffled flap | 0.3–1.8 | 13 | 3 | 35 | MittensMinnow |
| pond_cereal_koi | Cereal Koi | Uncommon | It makes a crunchy wake and leaves cereal loops floating behind. | Curved white koi with teal cereal-ring spots, orange tail, and a huge bowl-shaped forehead crest. | “Breakfast is swimming!”; cereal tinkle | 0.6–2.8 | 16 | 3 | 35 | CerealKoi |
| pond_rubber_duck_eel | Rubber Duck Eel | Uncommon | It quacks underwater, then looks surprised that bubbles came out. | Long yellow eel with orange beak, teal tail, and an enormous squeaky duck-shaped head crest. | “Quack-glub!”; rubber squeak | 0.7–3.2 | 18 | 4 | 35 | RubberDuckEel |
| pond_pocketwatch_pike | Pocketwatch Pike | Rare | It is always late, despite carrying a clock on its face. | Sharp emerald pike with bronze clock scales, cream hands, and a giant ticking forehead dial. | “Tick… snack time!”; quick ticking | 1.2–4.8 | 34 | 6 | 12 | PocketwatchPike |
| pond_jellybean_catfish | Jellybean Catfish | Epic | It changes colors after every snack and calls that a scientific discovery. | Round violet catfish with rainbow jellybean whiskers, mint fins, and a gigantic transparent candy belly. | “Jelly wobble!”; sweet bubble pop | 1.5–6.0 | 85 | 8 | 4 | JellybeanCatfish |

## River — 12 creatures

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| river_bootlace_bass | Bootlace Bass | Common | It ties its own laces into knots and blames the current. | Broad blue bass with brown boot scales, orange lace whiskers, and oversized tied shoe fin. | “Knot today!”; lace twang | 0.5–2.5 | 9 | 1 | 100 | BootlaceBass |
| river_pancake_perch | Pancake Perch | Common | It flips itself when startled and lands butter-side-up every time. | Flat golden perch with syrup-brown stripes, teal fins, and an enormous floppy pancake-shaped back crest. | “Flip me once!”; soft splat | 0.5–2.8 | 10 | 1 | 100 | PancakePerch |
| river_whistle_minnow | Whistle Minnow | Common | It whistles at rocks as though they are traffic officers. | Slim silver minnow with turquoise stripes, orange lips, and a comically oversized whistle-shaped bright nose. | “Pheeet, excuse me!”; bright whistle | 0.2–1.4 | 10 | 2 | 100 | WhistleMinnow |
| river_tinfoil_trout | Tinfoil Trout | Common | Its shiny hat keeps reflecting its own very confused face. | Streamlined blue trout with silver foil scales, lemon fins, and one enormous crinkled party hat. | “Shiny enough?”; foil crinkle | 0.7–3.0 | 12 | 2 | 100 | TinfoilTrout |
| river_soggy_spoonfish | Soggy Spoonfish | Common | It stirs the river in circles, then forgets what it was mixing. | Spoon-shaped teal fish with cobalt handle tail, orange gills, and a giant reflective bowl-shaped snout. | “Stirring… something!”; hollow clink | 0.4–2.2 | 12 | 2 | 100 | SoggySpoonfish |
| river_broomtail_pike | Broomtail Pike | Uncommon | It sweeps leaves downstream and expects a thank-you note. | Long jade pike with tan bristle tail, yellow belly, and an enormous broom-shaped rear fin. | “Whoosh, river clean!”; swish | 0.8–3.8 | 20 | 3 | 35 | BroomtailPike |
| river_slipper_salmon | Slipper Salmon | Uncommon | It wears slippers on its fins and slides through rapids sideways. | Muscular coral salmon with teal slipper fins, cream belly, and a huge fuzzy heel-shaped tail. | “Slide right in!”; rubbery squeak | 0.9–4.2 | 22 | 4 | 35 | SlipperSalmon |
| river_kettle_current_carp | Kettle Current Carp | Uncommon | It whistles before every turn, even when nobody asked for tea. | Round copper carp with blue kettle scales, cream spout, and enormous steaming lid dorsal fin. | “Tea is upstream!”; kettle whistle | 1.0–4.6 | 24 | 4 | 35 | KettleCurrentCarp |
| river_yoyo_eel | Yo-Yo Eel | Rare | It reels itself back to the same rock after every daring trip. | Ribbonlike violet eel with green yo-yo discs, orange eyes, and an oversized spinning spool tail. | “Down… and back!”; yo-yo zip | 1.0–5.0 | 48 | 5 | 12 | YoYoEel |
| river_umbrella_sturgeon | Umbrella Sturgeon | Rare | It opens its umbrella underwater and remains puzzled by the bubbles. | Armored slate sturgeon with yellow umbrella fins, teal spots, and a gigantic canopy-shaped dorsal sail. | “Rain or river!”; umbrella pop | 2.0–7.5 | 55 | 6 | 12 | UmbrellaSturgeon |
| river_tuba_trout | Tuba Trout | Epic | It announces every bite with a loud note and a tiny bow. | Chunky orange trout with brass tuba coils, navy fins, and an enormous bell-shaped mouthpiece snout. | “Ba-dum, splash!”; friendly brass blurt | 2.2–8.0 | 125 | 8 | 4 | TubaTrout |
| river_clockwork_otterfish | Clockwork Otterfish | Legendary | It winds its tail twice, then swims in a perfectly square lap. | Sleek bronze otterfish with teal gear plates, cream paws, and an oversized ticking tail crank. | “Two turns, then zoom!”; winding gears | 3.0–10.0 | 420 | 9 | 1 | ClockworkOtterfish |

## Ocean — 14 creatures

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| ocean_toastfin_tuna | Toastfin Tuna | Common | It swims in straight lines and insists it is perfectly toasted. | Torpedo-shaped coral tuna with golden toast scales, teal fins, and a huge crunchy bread crest. | “Fresh from the current!”; toast pop | 1.0–5.0 | 18 | 1 | 100 | ToastfinTuna |
| ocean_lunchbox_lobster | Lunchbox Lobster | Common | It packs seaweed for lunch and never remembers where it put it. | Square red lobster with navy lunchbox shell, yellow latch claws, and an oversized hinged backpack. | “Packed and pinching!”; lunchbox click | 0.8–4.5 | 20 | 1 | 100 | LunchboxLobster |
| ocean_bubblewrap_barracuda | Bubblewrap Barracuda | Common | It pops bubbles while trying to sneak up on absolutely everyone. | Pointy blue barracuda with clear bubblewrap scales, orange fins, and a comically oversized popping nose. | “Pop-pop, surprise!”; gentle bubble pops | 1.2–5.2 | 22 | 2 | 100 | BubblewrapBarracuda |
| ocean_sockwave_sardine | Sockwave Sardine | Common | It travels in a tiny school wearing one very long sock. | Small silver sardine with striped purple sock body, lime fins, and a dangling cuff tail. | “Sock it to the tide!”; fabric flutter | 0.3–1.5 | 16 | 2 | 100 | SockwaveSardine |
| ocean_cucumber_crab | Cucumber Crab | Common | It rolls instead of scuttling and calls that a clever shortcut. | Round green crab with cucumber-slice shell, coral claws, and an oversized bumpy pickle-shaped back carapace. | “Roll with it!”; crisp crunch | 0.6–3.0 | 20 | 2 | 100 | CucumberCrab |
| ocean_beachball_beluga | Beachball Beluga | Uncommon | It bounces off waves and asks them to keep score. | Plump white beluga with striped orange beachball belly, teal flippers, and a huge inflatable forehead. | “Your serve!”; hollow bounce | 2.0–8.0 | 38 | 3 | 35 | BeachballBeluga |
| ocean_sunglasses_squid | Sunglasses Squid | Uncommon | It wears shades at night and says the moon is too bright. | Star-shaped violet squid with bright orange shades, mint tentacles, and two enormous heart-shaped sunglass lenses. | “Too sunny down here!”; cool click | 1.2–5.5 | 36 | 3 | 35 | SunglassesSquid |
| ocean_teapot_ternfish | Teapot Ternfish | Uncommon | It pours seawater into its own spout and calls itself a fountain. | Long white ternfish with turquoise teapot body, coral spout, and a huge curved lid crest. | “A little pour?”; tea kettle chirp | 1.0–4.8 | 40 | 4 | 35 | TeapotTernfish |
| ocean_windup_walrus | Windup Walrus | Rare | It waddles in circles until someone remembers to turn its key. | Stocky navy walrus with brass windup key, cream tusks, and an oversized rotating clockwork belly. | “Please wind gently!”; spring boing | 3.0–12.0 | 105 | 5 | 12 | WindupWalrus |
| ocean_noodleback_ray | Noodleback Ray | Rare | It trails noodles behind and offers them to passing bubbles. | Diamond-shaped aqua ray with orange noodle ribbons, cream underside, and a huge tangled pasta cape. | “Slurp the current!”; noodle twang | 2.0–9.0 | 95 | 5 | 12 | NoodlebackRay |
| ocean_parasol_manta | Parasol Manta | Rare | It shades smaller fish from sunlight that never reaches them. | Wide teal manta with coral parasol spots, golden belly, and an enormous umbrella-like wing canopy. | “Shade is included!”; soft canopy flutter | 4.0–15.0 | 120 | 6 | 12 | ParasolManta |
| ocean_suitcase_swordfish | Suitcase Swordfish | Epic | It packs for long trips but never leaves the same reef. | Long blue swordfish with yellow suitcase armor, coral zipper stripe, and a giant luggage-handle bill. | “Boarding at the reef!”; zipper zip | 4.0–18.0 | 240 | 7 | 4 | SuitcaseSwordfish |
| ocean_popcorn_marlin | Popcorn Marlin | Epic | It pops kernels when excited, leaving a snack trail for crabs. | Tall indigo marlin with butter-yellow popcorn scales, orange bill, and an enormous fluffy kernel crest. | “Pop goes the marlin!”; popcorn crackle | 5.0–20.0 | 280 | 8 | 4 | PopcornMarlin |
| ocean_lighthouse_leviathan | Lighthouse Leviathan | Legendary | It lights the way home, even when it is already home. | Towering coral leviathan with striped white lighthouse horns, teal fins, and huge glowing beacon brow. | “Safe tide, sleepy eyes.”; distant foghorn | 10.0–45.0 | 1200 | 9 | 1 | LighthouseLeviathan |

## Toxic Swamp — 12 creatures

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| toxic_mossy_mugfish | Mossy Mugfish | Common | It grows moss in its mug and insists it is a garden. | Mug-shaped olive fish with lime moss cap, purple handle fins, and enormous chipped ceramic belly. | “Freshly steeped swamp!”; hollow glug | 1.0–4.0 | 22 | 1 | 100 | MossyMugfish |
| toxic_gummy_boot_guppy | Gummy Boot Guppy | Common | It squishes through mud and leaves tiny boot-shaped bubbles. | Short lime guppy with violet gummy-boot body, orange fins, and a huge wobbly sole tail. | “Squish, splash!”; gummy wobble | 0.4–2.5 | 22 | 1 | 100 | GummyBootGuppy |
| toxic_pickle_puffer | Pickle Puffer | Common | It puffs up whenever someone says the word sandwich. | Round green puffer with teal pickle bumps, yellow belly, and an enormous dill-shaped spiky crown. | “Not a sandwich!”; squeaky puff | 0.6–3.2 | 24 | 2 | 100 | PicklePuffer |
| toxic_button_bog_toad | Button Bog Toad | Common | It collects buttons and croaks each one a different name. | Squat purple toad with lime button spots, teal feet, and a huge stitched coat-shaped back. | “Croak, button, croak!”; soft button pop | 0.8–3.8 | 26 | 2 | 100 | ButtonBogToad |
| toxic_cauldron_carp | Cauldron Carp | Uncommon | It stirs swamp soup but refuses to share the recipe. | Round emerald carp with black cauldron belly, orange bubbles, and an oversized iron-pot dorsal fin. | “Stew-pendous!”; bubbling plunk | 1.5–6.0 | 48 | 3 | 35 | CauldronCarp |
| toxic_squeaky_swamp_eel | Squeaky Swamp Eel | Uncommon | It squeaks at frogs and gets politely squeaked back. | Long lime eel with purple rubbery stripes, teal eyes, and an enormous round squeaky-toy nose. | “Squeak you later!”; rubber squeak | 1.2–5.5 | 45 | 3 | 35 | SqueakySwampEel |
| toxic_lantern_lungfish | Lantern Lungfish | Uncommon | It glows whenever it takes a deep breath, which is often. | Bulbous green lungfish with violet lantern belly, yellow fins, and a huge glowing forehead bulb. | “Breathe in the glow!”; airy chime | 1.8–7.0 | 52 | 4 | 35 | LanternLungfish |
| toxic_compost_krakenlet | Compost Krakenlet | Rare | It sorts leaves by crunchiness and calls the piles compost. | Small teal kraken with brown leaf-bag mantle, lime tentacles, and a very oversized compost-bin head. | “Leaf it with me!”; leaf rustle | 2.0–8.0 | 120 | 5 | 12 | CompostKrakenlet |
| toxic_bubblesock_gar | Bubblesock Gar | Rare | It wears a sock on its snout and blows bubbles through the toe. | Pointy navy gar with striped yellow sock muzzle, lime fins, and giant bubbly toe-shaped bill. | “Toe-tally bubbly!”; underwater bloop | 2.5–9.0 | 135 | 6 | 12 | BubblesockGar |
| toxic_slime_pie_pike | Slime Pie Pike | Epic | It throws no pies; it simply carries one everywhere for company. | Sharp violet pike with lime slime-pie scales, teal fins, and an enormous wobbling whipped crest. | “Pie for the tide!”; jelly jiggle | 3.0–12.0 | 320 | 8 | 4 | SlimePiePike |
| toxic_grumble_gourd_gator | Grumble Gourd Gator | Legendary | It grumbles at its own reflection, then apologizes to the puddle. | Broad orange gator with green gourd armor, purple spots, and an oversized grumpy pumpkin jaw. | “Grr… sorry, puddle.”; mellow grumble | 8.0–30.0 | 950 | 9 | 1 | GrumbleGourdGator |
| toxic_moonlit_mold_whale | Moonlit Mold Whale | Mythic | It leaves glowing spores shaped like tiny moons wherever it naps. | Huge midnight whale with mint mold freckles, violet fins, and an enormous crescent-shaped glowing back. | “Night-night, little spores.”; dreamy low hum | 15.0–60.0 | 4200 | 10 | 0.25 | MoonlitMoldWhale |

## Cosmic Sea — 12 creatures

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| cosmic_starry_sporkfish | Starry Sporkfish | Common | It scoops starlight and keeps dropping it between its tines. | Spork-shaped navy fish with yellow star freckles, teal fins, and an enormous forked spoon snout. | “Scoop that sparkle!”; tiny cosmic clink | 1.0–5.0 | 32 | 1 | 100 | StarrySporkfish |
| cosmic_orbit_oatfish | Orbit Oatfish | Common | It circles its own oat like it is a tiny planet. | Round indigo fish with cream oat-ring belly, orange fins, and a huge floating cereal orbit. | “Oat goes around!”; gentle orbit hum | 0.8–4.0 | 34 | 1 | 100 | OrbitOatfish |
| cosmic_comet_buttonray | Comet Buttonray | Common | It zips past slowly, leaving a trail of misplaced buttons. | Diamond violet ray with gold button spots, aqua tail, and an oversized blazing comet-shaped fin. | “Button meteor!”; sparkling zip | 1.2–5.5 | 38 | 2 | 100 | CometButtonray |
| cosmic_nebula_noodlefish | Nebula Noodlefish | Uncommon | Its noodles form constellations, though none match the star charts. | Long purple fish with teal noodle streamers, pink belly, and a gigantic tangled nebula-shaped tail. | “Twirl among stars!”; noodle shimmer | 1.5–6.0 | 70 | 3 | 35 | NebulaNoodlefish |
| cosmic_galaxy_gumball_guppy | Galaxy Gumball Guppy | Uncommon | It changes orbit whenever someone shakes its imaginary gumball machine. | Round teal guppy with violet gumball spots, golden fins, and an enormous transparent candy dome. | “Pick a planet!”; soft gumball rattle | 0.8–4.5 | 75 | 3 | 35 | GalaxyGumballGuppy |
| cosmic_velvet_vacuum_eel | Velvet Vacuum Eel | Uncommon | It sucks up stardust and sneezes it back as glitter. | Long midnight eel with coral velvet stripes, silver nozzle mouth, and an oversized vacuum-hose tail. | “Achoo, stardust!”; airy vacuum whirr | 1.8–7.0 | 82 | 4 | 35 | VelvetVacuumEel |
| cosmic_planetary_pancake_ray | Planetary Pancake Ray | Rare | It stacks miniature planets and calls the pile breakfast. | Wide cobalt ray with golden pancake rings, mint belly, and an enormous syrup-dripping orbital fin. | “Stacked to orbit!”; syrupy plop | 3.0–12.0 | 180 | 5 | 12 | PlanetaryPancakeRay |
| cosmic_saturn_sifter_shark | Saturn Sifter Shark | Rare | It sifts moon dust for snacks and keeps the holes. | Streamlined navy shark with violet ring fins, lemon belly, and an enormous sieve-shaped dorsal crest. | “Nothing gets past my holes!”; sand sift | 4.0–15.0 | 210 | 6 | 12 | SaturnSifterShark |
| cosmic_meteor_muffin_manta | Meteor Muffin Manta | Epic | It lands softly, then asks the sea to rate its entrance. | Broad lilac manta with orange muffin-top wings, teal crumbs, and an oversized flaming pastry tail. | “Soft landing!”; muffled cosmic thump | 5.0–20.0 | 460 | 7 | 4 | MeteorMuffinManta |
| cosmic_corkscrew_crab | Cosmic Corkscrew Crab | Epic | It opens invisible bottles and celebrates with an empty glass. | Chunky blue crab with gold corkscrew claws, magenta shell, and an enormous spiraling forehead horn. | “Pop the vacuum!”; cork pop | 3.0–14.0 | 430 | 8 | 4 | CosmicCorkscrewCrab |
| cosmic_aurora_umbrella_whale | Aurora Umbrella Whale | Legendary | It shelters comets from rain that nobody else can see. | Towering violet whale with teal aurora stripes, orange umbrella fins, and huge glowing canopy tail. | “Stay dry, comet!”; shimmering whale song | 12.0–50.0 | 1800 | 9 | 1 | AuroraUmbrellaWhale |
| cosmic_infinity_cup_leviathan | Infinity Cup Leviathan | Mythic | It pours one endless cup of tea into another endless cup. | Vast navy leviathan with rainbow cup scales, silver fins, and an enormous bottomless teacup jaw. | “Refill forever!”; endless bubbling chime | 20.0–90.0 | 6500 | 10 | 0.25 | InfinityCupLeviathan |

## Secret creatures — 5, available in any zone

| Id | Name | Rarity | Funny description | Visual description (15 words) | Catchphrase / sound idea | Size kg | Base value | Difficulty | Weight | ModelName |
|---|---|---|---|---|---|---:|---:|---:|---:|---|
| secret_velvetkey_koi | Velvetkey Koi | Secret | It unlocks absolutely nothing, but still guards its tiny velvet key. | Silky white koi with teal keyhole spots, gold fins, and an enormous velvet key-shaped tail. | “The lock is somewhere!”; soft key jingle | 1.0–8.0 | 2500 | 9 | 1 | VelvetkeyKoi |
| secret_hushwhisker | The Hushwhisker | Secret | It whispers so softly that even the bubbles lean closer. | Round midnight catfish with mint whiskers, soft lavender belly, and an oversized moon-shaped silent bell. | “Shhh… splash.”; breathy bubble hush | 2.0–10.0 | 3000 | 9 | 1 | TheHushwhisker |
| secret_lantern_lint_loon | Lantern-Lint Loon | Secret | It collects lost lint and lights the way to laundry day. | Long teal loon with orange lantern chest, violet lint tufts, and an enormous scarf plume. | “Laundry stars ahead!”; warm lantern chime | 1.5–9.0 | 3200 | 10 | 1 | LanternLintLoon |
| secret_little_lullaby_lamprey | Little Lullaby Lamprey | Secret | It sings sleepy songs to rocks that have never needed a nap. | Ribbonlike indigo lamprey with pink music notes, cream belly, and an enormous sleepy crescent mouth. | “La-la-low tide.”; gentle humming | 1.0–7.0 | 2800 | 9 | 1 | LittleLullabyLamprey |
| secret_the_unspooled | The Unspooled | Secret | It keeps unrolling its scarf and politely asks the current to hold one end. | Long silver fish with coral spool scales, aqua stripes, and an impossibly long ribbon-like tail. | “Could you hold this?”; thread whirr | 2.0–12.0 | 4000 | 10 | 1 | TheUnspooled |

## Summary by zone and rarity

| Zone | Common | Uncommon | Rare | Epic | Legendary | Mythic | Zone total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pond | 5 | 3 | 1 | 1 | 0 | 0 | 10 |
| River | 5 | 3 | 2 | 1 | 1 | 0 | 12 |
| Ocean | 5 | 3 | 3 | 2 | 1 | 0 | 14 |
| Toxic Swamp | 4 | 3 | 2 | 1 | 1 | 1 | 12 |
| Cosmic Sea | 3 | 3 | 2 | 2 | 1 | 1 | 12 |
| **Zone total** | **22** | **15** | **10** | **7** | **4** | **2** | **60** |
| Secrets (any zone) |  |  |  |  |  | **5 Secret** | **5** |

## Effective default catch chances

These are before luck, mutations, or Creature of the Day. Each row's common zone pool is scaled to 99.5%; each secret creature is 0.1% in every zone.

| Zone | Total zone weight | Common each | Uncommon each | Rare each | Epic each | Legendary each | Mythic each | Secrets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pond | 621 | 16.023% | 5.608% | 1.923% | 0.641% | — | — | 0.1% each |
| River | 634 | 15.694% | 5.493% | 1.883% | 0.628% | 0.157% | — | 0.1% each |
| Ocean | 650 | 15.308% | 5.358% | 1.837% | 0.612% | 0.153% | — | 0.1% each |
| Toxic Swamp | 534.25 | 18.624% | 6.518% | 2.235% | 0.745% | 0.186% | 0.047% | 0.1% each |
| Cosmic Sea | 438.25 | 22.704% | 7.946% | 2.724% | 0.908% | 0.227% | 0.057% | 0.1% each |

## Future presentation notes

- Every model uses the same named `HoldPoint` attachment for reveal posing and an optional rarity `Highlight`.
- UI icons are generated from the model with a cached `ViewportFrame`; silhouettes remain hidden until the server reports a discovery.
- Size extremes are variants of the same creature entry. Mutations modify appearance and value only after a server-side roll.
- Keep catchphrases as original short lines. Sound ideas describe placeholder effects; they are not copies of existing audio or dialogue.
