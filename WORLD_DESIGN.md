# Cast a Brainrot — World Design

**Status:** Approved reference — progression values reconciled with the existing game.  
**Scope:** Reference for the Hub, five fishing zones, progression, atmosphere, NPCs, and performance work. No world objects or scripts should be built until this document is approved.

## 1. Theme and tone

Cast a Brainrot is a silly, colorful fishing adventure where original, absurd meme-style creatures live in unexpectedly magical waters. The humor is playful and kid-friendly: strange silhouettes, silly motion, and surprising environments rather than frightening imagery. All creature, character, and place names must be original and must not reference real-world brands or existing characters.

The Hub is a welcoming meeting place. Each zone has a distinct mood and visual identity, while keeping fishing, exploration, and navigation easy to understand on a phone screen.

## 2. Art style and palette

- **Style:** Low-poly, bright and saturated, with chunky forms, readable silhouettes, soft shadows, and minimal surface detail.
- **Primary palette:** Teal `#20B8B0`, orange `#F28A32`, yellow `#FFD34E`, and deep navy `#142B45`.
- **Zone accents:**
  - Pond — leaf green `#75B85A`
  - River — sky blue `#56BDE2`
  - Ocean — coral `#FF8066`
  - Toxic Swamp — lime `#A5D84A`
  - Cosmic Sea — violet `#9B7BFF`
- Use color and shape, not tiny text or fine detail, to distinguish interactive objects. Keep prompts and signs high-contrast and readable at mobile scale.
- Use simple Parts for most scenery. Reserve meshes and transparent effects for a few focal landmarks.

## 3. Map layout

The Hub sits at the center of a compact, spoke-like map. Paths and signposts provide the walking route; unlocked teleport pads can provide a faster return or zone-to-zone trip. Distances below are approximate path lengths from the Hub plaza, and walking times assume about 16 studs per second, excluding stops.

```text
                         POND
                     140 studs / 9 sec
                           |
        COSMIC SEA --- CENTRAL HUB --- RIVER --- OCEAN
        420 studs       SPAWN         220       320
        26 sec                         14 sec    20 sec
                           |
                    TOXIC SWAMP
                    260 studs / 16 sec
```

| Area | Route from Hub | Approx. travel time | Navigation cue |
|---|---:|---:|---|
| Pond | 140 studs | 9 sec | Green banners and a willow silhouette |
| River | 220 studs | 14 sec | Blue banners and flowing-water sound |
| Ocean | 320 studs | 20 sec on foot; about 15 sec by boat | Coral banners, pier, and lighthouse |
| Toxic Swamp | 260 studs | 16 sec | Lime-purple banners and lantern wisps |
| Cosmic Sea | 420 studs | 26 sec | Violet banners and a bright portal arch |

Ocean's Abyss fishing band is reached only by boat; the shallow beach and pier remain walkable. The Cosmic Sea route is physically visible from the Hub, but its gate stays closed until progression requirements are met. Keep the playable footprint compact and use clear terrain edges, barriers, and landmarks rather than a large empty void.

## 4. Progression gates

The server owns progression and validates every unlock. Prices and requirements live in one shared configuration table; the client only displays them. Coin amounts below are balancing proposals and can be tuned before implementation.

| Zone | Unlock requirement | Recommended rod | Notes |
|---|---|---|---|
| Pond | Unlocked by default | Wooden | Starter fishing, shallow and deep water |
| River | 500 Coins **or** own the Carbon Rod | Carbon | First progression gate; unlocks the River path |
| Ocean | River unlocked, own a boat, and 3,000 Coins | Neon | Boat permit/display is purchased at the Hub's Bait & Boat Shop; required for Abyss water |
| Toxic Swamp | River unlocked, Player Level 15, and 2,000 Coins | Neon | Dusk zone with a non-scary spooky-comedy mood |
| Cosmic Sea | Ocean unlocked, Rebirth 1, and own the Cosmic Rod | Cosmic | Endgame area; rebirth and level values are server-owned |

Existing rod prices are retained to preserve the established game economy: Wooden (free), Carbon (250 Coins), Neon (1,400 Coins), Cosmic (6,000 Coins). The River gate's alternate Carbon Rod route lets players progress through fishing rather than waiting for a single coin threshold. Zone and rod requirements must not form a circular dependency.

Progression data, quest rewards, and unlock checks should be centralized and validated on the server. If levels or rebirths are not yet present in the player profile, add them as server-owned profile fields before enabling those gates.

## 5. Lore and characters

### Five-line backstory

1. Hookster once found a tiny, humming hook tangled in the roots of the Giant Willow.
2. The hook belonged to an old tide-clock that had been keeping every lake, river, and sea perfectly ordinary.
3. When Hookster wound it backward, the waters filled with wonderfully nonsensical creatures.
4. The tide-clock's loose gears scattered across the five zones, making each waterway behave in its own peculiar way.
5. Now Hookster welcomes new anglers to explore, catch the oddballs, and help keep the tides delightfully weird.

### Hookster — Hub guide

- **Role:** Friendly guide, host of the Hub, and keeper of the tide-clock.
- **Look:** Original low-poly character with a broad rain hat, teal coat, orange scarf, and an oversized fishing hook used as a walking staff.
- **Personality:** Encouraging, gently silly, and never mean. Gives short tips about casting, selling, zones, and quests.
- **Interaction:** Talk prompt, short speech bubbles, idle animation, and daily tips. Dialogue is stored in a configuration module.
- **Naming constraint:** Hookster and all NPCs/creatures remain original designs with no borrowed likenesses, catchphrases, or brand references.

## 6. Landmarks

Each zone should have three to five bold landmarks visible from its entrance and recognizable in a small screenshot.

| Zone | Landmark list |
|---|---|
| Pond | Giant Willow; Crooked Dock; Glowing Lily Island; Mystery Chest |
| River | Rainbow Falls; Rickety Bridge; Campfire Corner; Rapids Bend |
| Ocean | Striped Lighthouse; Wreck Rock; Sunset Pier; Buoy Lane |
| Toxic Swamp | Bubble Cauldron; Stilt Shack; Lantern Grove; Gurgle Bog |
| Cosmic Sea | Moon Dock; Crystal Bridge; Comet Gate; Jellyfish Drift |

The Hub's focal points are the CAST A BRAINROT plaza sign, Hookster statue, Shop and Sell stalls, Index Museum, Trading Pavilion, leaderboard wall, and clearly labeled zone signposts.

## 7. Zone experience notes

- **Pond:** Calm, bright morning. Round lake, four dock cast spots, shallow perimeter and deep center, willow, lily island, reeds, and a floating signboard. Bird and soft-water sounds; low-rate fireflies and occasional client-only fish silhouettes.
- **River:** Lively afternoon. Winding river, compact waterfall, bridge cast spots, stepping stones, mossy rocks, tent, and a campfire prop. Rushing-water ambience and a small mist effect.
- **Ocean:** Warm sunset. Beach, long pier with six cast spots, lighthouse, partly submerged shipwreck, buoys, and boat dock. Shallow, deep, and boat-only Abyss water bands; waves and seagulls.
- **Toxic Swamp:** Spooky-funny dusk, never frightening. Green water, twisted trees, hanging moss, cauldron props, lantern wisps, stilt shack, and restrained fog. Use a lime-purple grade and sparse cartoon bubbles.
- **Cosmic Sea:** Magical night sky. Floating island chain, starry water plane, oversized moon, crystal docks, comet trails, and glowing jellyfish props. Use a restrained star/nebula sky treatment and calm synth ambience.

Each zone gets a named Folder, a `CastZone` marker for every fishing position, `FishingWater`-tagged water with `Zone` and `Depth` attributes, a sign showing its unlock requirement, a lighting preset, and placeholder ambient sound IDs in one config module. Hub water, if used decoratively, is not tagged and cannot be fished.

## 8. Environment and interaction plan

- The server runs a configurable 20-minute real-time day/night cycle and publishes the current time/state.
- Zone-specific lighting is blended locally by each client when entering a zone; it must not change the lighting seen by other players.
- The server selects Clear, Rain, or Fog weather. Rain may apply a small configured rare-weight bonus and a shorter bite wait; both effects are server-authoritative and shown with a “Rainy Day Bonus” banner.
- Zone detection uses bounded zone volumes and sends a “Now entering: [Zone]” notification. Fishing is permitted only at a valid `CastZone` beside matching tagged water.
- Zone ambience and music crossfade on the client and respect the player's volume settings.
- Fish-jump silhouettes are cosmetic, client-only, pooled, and rate-limited.
- A server-controlled Rift event may begin every 15–30 minutes, last three minutes, and boost rare odds only for players fishing in its zone. Announce it globally; calculate its effects on the server.
- Trading remains unavailable to players when Roblox policy disallows paid-item trading. Any later trading implementation must check that policy on the server.
- NPC dialogue is configuration-driven. Player-written text, if added later, must be filtered with TextService before display.
- Daily quests and hidden collectibles are server-validated. Proposed daily quests: catch 10 Commons, catch a Rare in the River, and sell 500 Coins' worth. Five collectibles per zone should reward modest Coins or XP and never block core progression.

## 9. Performance budget

Counts are targets for total BaseParts in each area, including props and local gameplay markers. Terrain voxels are not counted as Parts. Stay under the listed hard ceiling and prefer reuse, simple silhouettes, and grouped static geometry.

| Area | Target Parts | Hard ceiling | Max lights | Max active particle emitters |
|---|---:|---:|---:|---:|
| Hub | 350 | 500 | 6 | 2 |
| Pond | 650 | 900 | 6 | 3 |
| River | 700 | 950 | 6 | 3 |
| Ocean | 800 | 1,050 | 8 | 3 |
| Toxic Swamp | 650 | 900 | 6 | 3 |
| Cosmic Sea | 700 | 950 | 8 | 3 |

### Mobile and streaming plan

- Enable `StreamingEnabled` and tune streaming radii after walking the full route on a low-end/mobile simulation; keep the Hub and nearby path readable during streaming transitions.
- Keep all static geometry anchored. Disable `CanCollide`, `CanTouch`, and `CanQuery` on decorative parts unless they need that behavior; retain simple, intentional colliders for paths, barriers, prompts, cast markers, and fishing volumes.
- Keep lights and particles local to landmarks, use low rates and short lifetimes, and avoid dense transparent effects.
- Reuse a small number of meshes/materials for repeated props. Use simple collision geometry and avoid per-prop scripts.
- Pool client-only silhouettes, fireflies, mist, bubbles, and other recurring effects; never create unbounded instances.
- Test zone entrances, teleports, and barriers with streaming enabled so no player can fall through an unloaded transition or bypass a locked gate.
- Verify each area's Part count against this table after building and report counts before/after optimization.

## Approval checkpoint

This document is the design reference for the requested Hub, Pond, River, Ocean, Toxic Swamp, Cosmic Sea, NPCs, quests, and environment systems. The creator approved proceeding with implementation.
