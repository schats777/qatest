# 02 · Кадры: 17 шотов

Формат каждого шота:
- **Строка** — что поёт голос в этот момент.
- **План** — оптика, высота камеры, свет.
- **REF** — какие референсы приложить к генерации кадра.
- **КАДР** — промт в Midjourney / Flux (16:9, 35mm-фактура).
- **ДВИЖЕНИЕ** — промт в Kling / Runway / Luma (img2video, 5–10 с).
- **Заметка** — что именно здесь важно не испортить.

Общая формула стиля из `01-bible.md` уже включена в каждый промт кадра — её не надо добавлять второй раз.

Предполагаемый хронометраж: **2:45** (165 с), 17 шотов × 8–10 с, с запасом на перебивки.

---

## S01 · «Золотые маковки церквей над рекою»

**План:** общий, 35 mm, камера 1,7 м над водой, утро, туман, солнце сзади-слева.
**REF:** L1.

**КАДР**
```
Wide establishing shot at dawn: small Russian village on the bend of a slow river,
whitewashed Orthodox church with five golden onion domes and a modest bell tower
rising above morning mist, willows on the bank, a wooden jetty with wet planks,
still water reflecting the domes, thin mist drifting in layers, low warm sun behind
the mist rimming the crosses with light, no people; shoot on 35mm film stock,
Kodak Portra 400, natural available light, fine grain, muted warm color grade,
soft highlights, no HDR, 1990s Russian countryside, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 10 c, image-to-video, camera movement: slow)**
```
Slow low aerial push forward 3 meters above the water toward the church, mist drifting
left to right in layers, gentle ripples and reflection distortion on the water surface,
willow branches swaying slightly in the foreground, a few birds crossing the sky,
bell rope moving faintly; the church and domes stay fixed and undistorted; no people,
no camera shake, no morphing, locked natural daylight
```

**Заметка.** Это первый кадр — он задаёт всё. Должен читаться как кадр из документального фильма, а не как открытка. Если туман вышел «молочным одеялом» — снижайте `mist` до `thin haze`. Купола не должны блестеть как пластик: держите `soft highlights`, бракуйте варианты с HDR.

---

## S02 · «Земляника спелая с парным молоком»

**План:** макро, 100 mm, f/2.8, стол в тени под яблоней, контровой свет из-за листвы.
**REF:** L2, C2 (её руки/передник).

**КАДР**
```
Macro close-up on a weathered wooden table under an apple tree: a chipped white enamel
bowl filled with small wild strawberries, thick warm farm milk being poured from a
simple clay jug, the stream catching backlight so it glows, a few strawberries spilled
on the worn tabletop, an old tin spoon, a linen cloth with a visible darn, dappled
shade with hot patches of sunlight; a woman's weathered hands enter the frame from the
right holding the jug, only hands and the edge of a faded apron visible; shoot on 35mm
film stock, Kodak Portra 400, natural available light, fine grain, muted warm color
grade, soft highlights, unretouched realistic skin texture, shallow depth of field f/2.8,
cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 5–8 c, motion brush: только струя и рука)**
```
Milk pours steadily from the clay jug into the enamel bowl, the surface swirling and
folding in slow motion, strawberries rocking slightly, dappled light shifting as leaves
move above, a single drop running down the outside of the bowl, tiny dust motes in the
backlight; very slow push-in of 5 percent; hands stay anatomically correct and do not
change shape; no face, no camera shake
```

**Заметка.** Струя молока — идеальный объект для анимации: движение локальное, риск морфинга минимален. Руку держите наполовину в кадре. Если пальцы «поплыли» — перегенерируйте кадр, а не видео.

---

## S03 · «Я бегу по скошенной траве»

**План:** общий, 35 mm, камера на высоте 0,9 м (уровень ребёнка), контровой свет, вечер.
**REF:** C1, L3.

**КАДР**
```
Low-angle tracking shot at a child's eye level: a barefoot five-year-old boy running
directly toward camera through a freshly mown meadow, arms out, mouth open in a shout of
joy, straw and cut grass flying up around his ankles, tall dry grass stems blurred in
the extreme foreground, low golden sun behind him creating a rim of light and warm lens
flare, long shadows across the mown rows, dust hanging in the air; shoot on 35mm film
stock, Kodak Portra 400, natural available light, handheld documentary camera, slight
motion blur on the legs, fine grain, muted warm color grade, soft highlights, no HDR,
unretouched realistic skin texture, 1990s Russian countryside, cinematic 16:9
--ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling / Luma 8–10 c)**
```
The boy runs toward the camera at full speed, bare feet striking the cut grass, straw
and dust kicking up behind him, his t-shirt flapping, hair blown back, the camera
retreats backwards at the same speed keeping him framed at chest height, foreground
grass whipping past; energetic handheld feel but stable subject; face stays consistent
and undistorted; no slow motion, no speed ramp
```

**Заметка.** Самый рискованный шот по анатомии. Требования к кадру: ноги в фазе бега, но не «резинки», руки не сливаются с телом. Генерируйте 6–8 вариантов. В анимации не просите «бежит быстро» — просите `runs toward camera at the same speed as the camera retreats`: так модель не «ускоряется» и не ломает лицо.

---

## S04 · «Небо голубое высоко»

**План:** верхний ракурс на мальчика, лежащего в траве; небо — 2/3 кадра; 35 mm.
**REF:** C1, L3.

**КАДР**
```
Overhead shot looking down at a five-year-old boy lying on his back in mown grass,
hands behind his head, eyes open looking straight up past the camera, the tall blue
summer sky filling the upper two thirds of the frame with two small cumulus clouds,
grass blades crossing the foreground in soft focus, sunburned freckled face half in
sunlight, striped t-shirt wrinkled; shoot on 35mm film stock, Kodak Portra 400,
natural available light, fine grain, muted warm color grade, soft highlights, no HDR,
unretouched realistic skin texture, shallow depth of field, cinematic 16:9
--ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 5–8 c)**
```
Clouds drift slowly across the blue sky from left to right, grass blades sway in a light
breeze and pass across the foreground, the boy blinks twice and his chest rises and falls
calmly, a small insect crosses the air; very slow tilt upward from his face toward the
sky; keep proportions and facial features stable, no morphing, no added people
```

**Заметка.** Это выдох после бега. Здесь важна тишина — не добавляйте движения камеры больше, чем медленный тилт. Облака плывут медленно: если модель гонит их, снижайте `clouds drift slowly` до `clouds barely move`.

---

## S05 · «Я ещё мальчишка лет пяти»

**План:** крупный портрет, 85 mm f/1.8, солнце сбоку, ветер, вечер.
**REF:** C1.

**КАДР**
```
Intimate close-up portrait of a sunburnt five-year-old Russian boy in a mown field,
freckles across his nose, one missing lower front milk tooth visible in a wide open
laugh, short sun-bleached hair blown sideways by the wind, grey-blue eyes squinting
slightly against the low sun, half of his face in warm light and half in soft shadow,
a strand of cut grass stuck to his cheek, background reduced to a warm blur of field
and a distant white church dome; shoot on 85mm lens, Kodak Portra 400, natural
available light, fine grain, muted warm color grade, soft highlights, no HDR,
unretouched realistic skin texture with visible pores and fine vellus hair,
documentary casting, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Luma / Kling 5 c, только микро-движение)**
```
The boy laughs, eyes narrowing, hair and a loose grass strand moving in the wind, tiny
head movement as if he is about to look away, sunlight shifting slightly; camera almost
still with a 2 percent push-in; preserve exact facial identity, no lip sync, no morphing,
no added teeth
```

**Заметка.** Ключевой портрет клипа: по нему зритель «узнаёт» героя в финале. Не делайте липсинк: в песне это не поётся от лица ребёнка, а микро-мимика выглядит достовернее.

---

## S06 · «Бабушкины сказки про любовь и отвагу»

**План:** средний план, 50 mm, вечер, настольная лампа, окно с геранью; 1,2 м.
**REF:** C2, C1, L2.

**КАДР**
```
Warm evening interior, medium two-shot: a grandmother in her sixties with grey hair in a
low bun sits in an old armchair telling a story, hands raised mid-gesture, her grandson
of five sits on the floor at her knees, chin on his palms, looking up at her, mouth
slightly open; a single table lamp behind her throws warm rim light, geraniums in tin
cans on the windowsill, lace curtain, wall of faded family photographs, dust floating in
the light beam, the rest of the room falling into soft darkness; shoot on 50mm lens,
Kodak Portra 400, natural available light plus a single practical lamp, fine grain,
muted warm color grade, soft highlights, unrealistically dark corners without fill,
unretouched realistic skin texture, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 8–10 c)**
```
The grandmother speaks softly and gestures with one hand, her head tilting; the boy
listens without moving except for a slow blink; the lamp filament flickers faintly, the
lace curtain stirs at the window, dust drifts through the light; extremely slow lateral
drift of 10 cm to the right; both faces stay stable and undistorted, no lip sync,
no extra hands
```

**Заметка.** Два человека в кадре — самый частый источник брака (лишние руки, слияние тел). Держите их на разных глубинах: бабушка ближе к камере, мальчик дальше, между ними просвет. Проверяйте руки бабушки — она жестикулирует.

---

## S07 · «Дедовы медали „За Берлин“ и „За Прагу“»

**План:** макро, 100 mm, f/2.8, утро, свет из окна сбоку; лёгкая пыль.
**REF:** C3.

**КАДР**
```
Extreme close-up of a grandfather's dark wool waistcoat with two rows of Soviet military
medals on a bar pinned to the left breast, the metal worn and slightly tarnished, ribbons
faded, one medal hanging at a small angle, the fabric showing pilling and a mended
button; his weathered hand rests beside the medals, index finger touching one of them,
deep wrinkles and a wedding ring, thumbnail worn; beside the waistcoat on the table a
corner of a black-and-white front-line photograph in a cardboard frame is visible out of
focus; soft morning window light from the left, dust in the air; shoot on 100mm macro
lens, Kodak Portra 400, natural available light, fine grain, muted warm color grade,
soft highlights, no HDR, unretouched realistic skin texture, shallow depth of field,
cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 5 c, macro)**
```
The old man's thumb slowly rubs the surface of one medal, a thin finger of window light
moves across the metal as the curtain sways, dust motes drift, the medal swings a few
millimeters on its ring; almost imperceptible 3 percent push-in; metal reflections
coherent, no text generation on the medals, no morphing of fingers
```

**Заметка.** **Не просите модель написать «За Берлин» и «За Прагу»** — кириллица на медалях всегда выходит мусором. Награды держите в мягком фокусе, надписи не читаемыми, а названия отдайте титрам в монтаже. Отдельно проверьте: погоны, планки, звёзды — без выдуманных орденов крупным планом.

---

## S08 · «И весенний праздничный салют»

**План:** общий, 35 mm, ночь, камера 1,5 м, силуэты на берегу; отражения в воде.
**REF:** L1.

**КАДР**
```
Wide night shot: spring fireworks bursting above the dark silhouettes of village roofs
and the church domes, reflections of the explosions streaking in the black river in the
foreground, a small crowd of villagers standing on the bank seen only as dark shapes,
one child sitting on an adult's shoulders silhouetted against the light, bare tree
branches in the foreground, smoke drifting through the glow; shoot on 35mm film stock,
Kodak Portra 800, long exposure with visible slight motion trail on the sparks, natural
night, fine grain, muted color grade with cool blue shadows and warm bursts, no HDR
--ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 8 c, ночное видео)**
```
Fireworks burst one after another above the roofs, sparks falling and fading, dense smoke
drifting slowly to the right, reflections rippling in the river, the silhouettes on the
bank shifting slightly, the child on shoulders raising one arm; camera locked off with a
very slow tilt up; no flicker, no exposure pumping, no added people, no text
```

**Заметка.** В ночных шотах модели любят «мигать» экспозицией — это лечится в посте (deflicker), но лучше сразу генерировать 3–4 варианта и брать самый стабильный. Силуэты людей держите мелкими и без деталей: лица в ночи всё равно не читаются, зато риск брака нулевой.

---

## S09 · «Знаю, что все вместе мы – народ!»

**План:** общий, 35 mm, сумерки, длинный стол под яблоней, гирлянда, тёплый свет.
**REF:** L2, C2, C3.

**КАДР**
```
Wide shot of a long wooden table set in a village yard under an apple tree at dusk, three
generations of a family gathered after a spring holiday, mismatched chairs and benches,
plates of pies and boiled potatoes, glasses raised, a samovar, a garland of small bulbs
strung between branches, several portrait photographs of veterans in cardboard frames
standing upright against the glasses, children running between the adults' legs, warm
light from the bulbs and one window, cool blue dusk sky above the fence; shoot on 35mm
film stock, Kodak Portra 400, natural available dusk light plus practical bulbs, fine
grain, muted warm color grade, soft highlights, unretouched realistic skin texture,
cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 10 c)**
```
People at the table talk and gesture naturally, one man raises a glass, a child darts
between the benches, the garland bulbs sway slightly, smoke from a cigarette rises,
the dusk deepens by one stop over the shot; slow steady dolly right along the table;
keep all faces stable, do not add new people, no lip sync
```

**Заметка.** Многофигурная сцена — генерируйте её как «застывшую фотографию» и анимируйте минимально. Любое активное движение в толпе = каша из рук. Достаточно покачивания гирлянды и одного поднятого тоста.

---

## S10 · «Это всё моё родное» (припев, широкий проход)

**План:** рельсовый проезд сбоку, 35 mm, камера 1,1 м, золотой час, длинный фокус.
**REF:** C1, L1, L3.

**КАДР**
```
Side tracking wide shot: the five-year-old boy runs along a path between the mown meadow
and the river bank, the white church with golden domes and the bell tower visible across
the water in the middle distance, low sun raking the grass, his reflection flickering in
the river, dust trail behind him, a fishing boat pulled up on the far bank, warm haze;
shoot on 35mm film stock with a 50mm lens, Kodak Portra 400, natural available light,
fine grain, muted warm color grade, soft highlights, no HDR, unretouched realistic skin
texture, 1990s Russian countryside, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 10 c, tracking)**
```
The boy runs left to right through the frame, the camera tracks alongside him at the same
speed, grass and riverbank scrolling past, heat haze shimmering, a bird lifting off the
water; keep the church and horizon stable and level; subject stays sharp, no distortion,
no slow motion
```

**Заметка.** Первый припев — точка «мы дома». В монтаже сюда вставляйте короткие врезки по 6–8 кадров: S02 (молоко), S06 (руки бабушки), S07 (медали), S08 (салют). Так припев набирает плотность без новых генераций.

---

## S11 · «Время равнодушное пройдёт по округе»

**План:** общий, 35 mm, камера 1,6 м, поздняя осень, пасмурно, после дождя.
**REF:** L4, C4.

**КАДР**
```
Wide cool-toned shot of an adult man of about thirty-seven walking away from camera along
a wet sidewalk between grey panel apartment blocks on the outskirts of a Russian city,
late autumn, bare trees, overhead wires, puddles reflecting a flat overcast sky, a few
anonymous pedestrians in the far background with umbrellas, dull low-contrast light,
the man small in the frame, shoulders slightly hunched, carrying a worn leather bag;
shoot on 35mm film stock, Kodak Portra 400 pushed one stop, natural overcast light,
fine grain, muted cool blue-grey grade, no HDR, documentary framing, slightly crooked
horizon, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 8–10 c, follow)**
```
The man walks away from camera at a steady pace, his coat moving with each step, puddles
rippling in a light drizzle, distant pedestrians walking past out of focus, thin steam
rising from a vent; slow steady push-in behind him at walking speed; keep his silhouette
consistent, no face turn, no added foreground people, no speed change
```

**Заметка.** Резкий контраст с предыдущим шотом: тепло → холод. Кадр должен быть «скучным» — это и есть равнодушие. Не улучшайте композицию, не выравнивайте горизонт: косина работает на смысл.

---

## S12 · «Вычеркнув родные для меня адреса»

**План:** средний, 50 mm, пасмурно, камера 1,5 м; дом детства, изменённый.
**REF:** C4, L2 (но в сегодняшнем состоянии).

**КАДР**
```
Medium shot: the adult man stands motionless in front of his childhood village house,
which has changed — new plastic windows in the old carved frames, a blank metal gate,
the apple tree cut down leaving a pale stump, a rusty satellite dish on the wall, the
yard overgrown and empty, one lace curtain moving behind a window; he faces the house,
not the camera, hands in pockets, breath faintly visible in cold air; flat grey daylight,
wet ground, no people; shoot on 50mm lens, Kodak Portra 400, natural overcast light,
fine grain, muted cool grade with a single warm patch of memory in the old wood,
documentary framing, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Luma / Kling 8 c)**
```
The man stands still and only breathes, shoulders rising and falling slightly, the lace
curtain in the window shifts, a thin branch moves in the wind, a few leaves drift down;
very slow push-in of 5 percent toward the house, not the man; no walking, no head turn,
no new people, no morphing
```

**Заметка.** «Вычеркнутые адреса» лучше всего читаются на контрасте: старый резной наличник + новое пластиковое окно в нём. Это одна деталь, которая делает всю историю. Проверьте, что эпохи не смешались в мусор — пластиковое окно должно быть одно, аккуратно, а не «сайдинг на весь дом».

---

## S13 · «Мы познаем прибыль и расчёт»

**План:** средний/деталь, 35 mm, холодный офисный свет, камера 1,6 м.
**REF:** C4.

**КАДР**
```
Cold fluorescent-lit office interior, over-the-shoulder shot of two men in shirts at a
long table covered with printed spreadsheets, a laptop, two phones face up, a calculator,
cold coffee in paper cups, a stack of documents with highlighted figures, blinds cutting
hard stripes of pale light across the room, one man's hand pointing at a column of
numbers with a pen, faces out of frame or half in shadow; no readable text, no logos,
no brand names; shoot on 35mm lens, digital-adjacent but still film-grained, Kodak Portra
400, harsh overhead fluorescent light, fine grain, desaturated cool grade, no HDR,
documentary framing, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 8 c)**
```
The pen taps twice on the paper and slides down the column, one man leans forward, the
laptop screen glow flickers across his shirt, papers shift slightly, blinds move a
millimetre; slow lateral drift of 15 cm; keep hands and fingers anatomically correct,
no readable generated text, no logo appearing, no face morphing
```

**Заметка.** Генерируйте без читаемого текста: любые «цифры» на бумагах модель превратит в абракадабру. Достаточно полос подчёркивания и колонок. Рука с ручкой — точка риска, держите её в фокусе и проверяйте пальцы.

---

## S14 · «Перестанем видеть небеса»

**План:** нижний ракурс, 35 mm, камера 1,1 м, пасмурный день, узкая полоса неба.
**REF:** L4.

**КАДР**
```
Low-angle shot from knee height on a crowded city sidewalk: a stream of pedestrians
walking toward camera with their heads down, faces lit from below by phone screens, only
a narrow strip of grey sky visible between the panel buildings and the tangle of overhead
wires, one figure standing still in the middle of the moving crowd, head tilted back,
looking straight up; shallow depth of field, motion blur on the passers-by, cold flat
daylight; shoot on 35mm lens, Kodak Portra 400 pushed one stop, natural overcast light,
fine grain, muted cool blue-grey grade, no HDR, documentary framing,
cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Runway / Kling 8 c)**
```
The crowd keeps walking toward and past the camera, shoulders and coats brushing the
frame, phone screens glowing, while the single standing figure remains still and slowly
lifts his head further back to look at the sky; camera locked low; one clear focal
subject, no faces merging, no extra limbs, no flicker
```

**Заметка.** Смысл кадра — вертикаль: люди внизу, небо наверху, и только один смотрит вверх. Небо обязательно оставьте видимым, иначе метафора исчезнет. Толпа должна быть размыта — так модель не будет «дорисовывать» лица.

---

## S15 · «И когда мне станет тяжело»

**План:** крупный/средний, 50 mm f/1.4, ночь, один источник — окно; камера 1,2 м.
**REF:** C4.

**КАДР**
```
Night interior, medium close-up of the adult man sitting alone at a kitchen table in a
small city flat, elbows on the table, forehead resting against his clasped hands, eyes
closed, an untouched glass of tea steaming beside him, one bare bulb off, cold blue light
from a window with rain running down the glass, a folded old photograph lying face down
on the table edge, peeling linoleum, a wall calendar; quiet and still, no melodrama;
shoot on 50mm lens at f/1.4, Kodak Portra 400, single window light source, deep shadows,
fine grain, muted cold grade with one warm highlight on the tea, no HDR,
unretouched realistic skin texture, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Luma 5–8 c, минимальное)**
```
The man breathes slowly, shoulders rising and falling, rain runs down the window glass in
varying streams, faint steam curls from the tea, the photograph edge lifts slightly in a
draught; extremely slow push-in of 4 percent; no head lift, no speaking, no light flicker,
no morphing
```

**Заметка.** Самая тихая точка клипа перед возвращением. Здесь работает не действие, а дыхание и дождь. Не просите «плачет» — получите гримасу. Достаточно закрытых глаз и одной детали: перевёрнутая фотография.

---

## S16 · «Я снова скажу себе, всем временам назло…»

**План:** общий, 50 mm, рассвет, камера 1,6 м, туман, тёплый контровой свет.
**REF:** C4, L1, L3.

**КАДР**
```
Wide dawn shot from behind: the adult man walks through tall wet grass toward the small
white church with golden domes, mist lying in the low ground, his coat and the grass
catching the first warm light, his silhouette dark against the glowing mist, a narrow
dirt path, birds lifting from the river, everything still and clean after rain; shoot on
50mm lens, Kodak Portra 400, natural dawn light, fine grain, warm grade returning after
the cold city scenes, soft highlights, no HDR, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 10 c, approach)**
```
The man walks steadily away from camera toward the church, parting the tall grass with
his hands, mist drifting slowly across the path, birds rising in the distance, his coat
moving with the steps; camera follows him at a slow walking pace, slight rise; keep the
church and domes stable and undistorted, no slow motion, no added figures
```

**Заметка.** Возвращение тепла — визуальная рифма к S01. Тот же ракурс на церковь, но теперь в кадре есть человек. Если есть возможность, снимите S16 и S01 с одной точки: склейка «пусто → человек» работает без слов.

---

## S17 · «Это то, что не купить и не отнять»

**План:** общий → финальный, 50 mm, закат, камера 1,2 м, тишина.
**REF:** C4, C1 (для дальнего плана), L3, L1.

**КАДР**
```
Final wide shot at sunset: the adult man stands motionless in the mown meadow facing away
from camera, holding a small handful of wild strawberries in his open palm, the white
church with golden domes far away across the river, warm low sun behind the tree line,
long shadows, a single child's striped t-shirt hanging on a fence post in the
foreground out of focus, the field empty and quiet; shoot on 50mm lens, Kodak Portra 400,
natural sunset light, fine grain, warm muted grade, soft highlights, no HDR,
cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling 10 c, финал)**
```
The man stands still, his shoulders settling as he exhales, the grass moving in slow
waves around him, the strawberries catching the last light in his palm, his fingers
closing gently over them as the light fades by half a stop; very slow push-in and a
gradual fade toward darkness at the end; no turning around, no face reveal, no added
people, no morphing
```

**Заметка.** Не показывайте его лицо в финале — зритель уже собрал его сам. Последняя деталь — детская футболка на столбе: она связывает взрослого и мальчика без флешбэка. Если нужен более прямой финал, замените футболку на бегущего вдали ребёнка (силуэт, без деталей).

---

## Опционально · S18: вокалист в кадре (если в клипе снимается исполнитель)

Если артист появляется в клипе, сгенерируйте для него отдельный референс-лист (C5) и добавьте 2–3 шота «поющий в поле / у церкви», снятых так же: 85 mm, контровой свет, ветер.

**КАДР**
```
Medium close-up of a male singer in his forties standing in a mown field at golden hour,
singing into the camera with quiet intensity, wind moving his hair and open collar shirt,
the church domes far behind him out of focus, warm rim light on his cheek and jaw,
eyes slightly wet; shoot on 85mm lens, Kodak Portra 400, natural available light,
fine grain, muted warm grade, soft highlights, no HDR, unretouched realistic skin
texture, cinematic 16:9 --ar 16:9 --style raw
```

**ДВИЖЕНИЕ (Kling + липсинк в постобработке)**
```
The singer sings, jaw and lips moving naturally with the phrasing, a slow blink, hair
moving in the wind, subtle sway of the shoulders; camera nearly locked with a 3 percent
push-in; accurate lip movement, stable identity, no morphing, no hand gestures
```

**Заметка.** Липсинк почти всегда делается отдельно (Hedra, Kling lipsync, Sync.so, LatentSync): сначала генерируете чистое видео с пением, потом подаёте на него аудиодорожку. Прямой запрос «поёт эту песню» модель не выполнит — артикуляции будут произвольными.
