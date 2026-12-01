# 01 · Стиль-библия

Всё, что ниже, повторяется в каждом промте дословно или коротким тегом. Это не украшение: именно повторяющиеся формулировки держат клип единым.

---

## 1. Общий визуальный код

**Формула стиля (вставлять в конце каждого промта кадра):**

```
shoot on 35mm film stock, Kodak Portra 400, natural available light, handheld
documentary camera, shallow depth of field f/2, fine grain, muted warm color grade,
soft highlights, no HDR, unretouched realistic skin texture, 1990s Russian countryside,
cinematic 16:9
```

**Почему так:**
- `Kodak Portra 400` + `fine grain` — убирает «пластиковую» гладкость, даёт фотографическую фактуру.
- `natural available light` + `soft highlights` — защищает от пересветов и студийного глянца.
- `unretouched realistic skin texture` — главный анти-«нейро»-тег: без него лица выходят восковыми.
- `documentary camera` + `f/2` — задаёт репортажную манеру, а не рекламу.

**Единый цветовой сценарий:**
- **Прошлое (детство, бабушка, дед):** тёплые охристые полутона, зелёный с желтизной, выцветшая плёнка, лёгкие засветки в кадре.
- **Настоящее (город, «время равнодушное»):** холодный серо-синий, низкий контраст, воздух с пылью/смогом, плоское небо.
- **Возврат к родному:** постепенно возвращается тепло — финальные кадры снова тёплые, но светлее и чище, чем в детстве.

**Оптика:** 35 mm — общий план и движение; 50 mm — средний план; 85 mm f/1.8 — портрет; 50 mm макро (или 100 mm macro) — детали (молоко, земляника, медали).

**Высота камеры:** детские сцены — на уровне глаз пятилетнего (около 1 м от земли). Взрослые сцены — 1,5–1,6 м. Это сильный приём: зритель физически «становится» ребёнком.

---

## 2. Персонажи (референс-листы)

Первым делом сгенерируйте по 1 листу на персонажа. Это ваши «фотографии со съёмок» — их прикладываете к каждому кадру с этим героем.

### C1 · Мальчик, 5 лет (главный герой)

```
Character reference sheet, five-year-old Russian boy, summer 1994, round sun-burnt face,
freckles across nose and cheeks, short light-brown hair slightly bleached by sun and
ruffled, grey-blue eyes, missing one lower front milk tooth, small scratch on left knee,
wearing a washed-out striped cotton t-shirt in faded red and cream, khaki shorts with a
worn hem, barefoot, dusty feet; three views: full-body front, three-quarter profile,
close-up of face with neutral and laughing expression; plain warm grey seamless
background, soft even daylight, 85mm lens, Kodak Portra 400, realistic skin texture,
documentary casting photo, no retouching --ar 3:2
```

### C2 · Бабушка, ~65 лет

```
Character reference sheet, Russian grandmother, 65 years old, sturdy build, grey hair
gathered in a low bun with a few loose strands, deep laugh lines, sun-weathered tanned
skin, warm brown eyes behind simple round metal-frame glasses, floral print cotton dress
in muted blue, knitted cardigan over shoulders, faded apron with small burn marks,
worn house slippers; three views: full body front, seated three-quarter, close-up of
face smiling and thinking; plain warm grey background, soft window daylight, 85mm,
Kodak Portra 400, documentary casting photo, no retouching --ar 3:2
```

### C3 · Дед, ~70 лет

```
Character reference sheet, Russian grandfather, 70 years old, lean and upright, short
white hair combed back, white stubble, deep sun creases, a small scar on the left
cheekbone, wearing a white cotton shirt buttoned to the top under a dark grey wool
waistcoat, dark trousers, polished but old leather shoes; on the left breast of the
waistcoat two rows of military medals on a bar; three views: standing full body,
seated three-quarter, close-up of face serious and softening into a smile; plain warm
grey background, soft daylight, 85mm, Kodak Portra 400, documentary casting photo,
no retouching --ar 3:2
```

### C4 · Взрослый герой (лирический герой, 35–40 лет)

```
Character reference sheet, Russian man 37 years old, similar facial structure and
grey-blue eyes as a five-year-old boy, short dark-blond hair with a few grey strands,
light stubble, tired but open face, wearing a simple dark navy jacket over a grey
knitted sweater, no logo, worn leather shoulder bag; three views: full body front,
walking three-quarter, close-up neutral and close-up with wet eyes; plain cool grey
background, overcast daylight, 85mm, Kodak Portra 400, documentary casting photo,
no retouching --ar 3:2
```

> C4 должен быть **узнаваемо тем же человеком**, что C1 вырос. Генерируйте C4, приложив C1 как референс, с пометкой `same person as reference, aged 32 years`.

---

## 3. Локации (референс-листы)

Генерируются один раз, потом прикладываются ко всем кадрам в этой локации.

### L1 · Церкви над рекой (утро, туман)

```
Location reference, small Russian village at the bend of a slow river, whitewashed
church with five golden onion domes and a modest bell tower, morning mist over the
water, willow trees, wooden jetty, wet grass, low sun behind the mist; empty of people;
natural light only, no HDR, muted warm grade, 35mm, Kodak Portra 400 --ar 16:9
```

### L2 · Бабушкин дом и двор (лето)

```
Location reference, old Russian village wooden house with carved window frames painted
faded blue, sunflowers along the fence, geraniums in tin cans on the windowsill, a
wooden table under an apple tree, woven rug and bench, chickens, dusty path, midday
summer light with soft haze; natural light only, muted warm grade, 35mm,
Kodak Portra 400 --ar 16:9
```

### L3 · Скошенный луг и голубое небо

```
Location reference, wide mown meadow with rows of cut grass drying in the sun, tall
blue summer sky with a few small cumulus clouds, distant tree line, heat shimmer near
the ground; empty; midday, natural light, no HDR, 35mm, Kodak Portra 400 --ar 16:9
```

### L4 · Город (настоящее, «время равнодушное»)

```
Location reference, modern Russian city outskirts in late autumn, grey panel apartment
blocks, wet asphalt after rain, bare trees, overhead wires, dull overcast sky,
low contrast, muted cool blue-grey grade, empty of close people, 35mm,
Kodak Portra 400 pushed one stop --ar 16:9
```

---

## 4. Универсальный негатив

**Midjourney:** `--no text, watermark, logo, extra fingers, deformed hands, plastic skin, HDR, oversaturated, studio lighting, cartoon, anime, CGI, 3d render, airbrushed`

**Flux / SDXL (negative prompt):**
```
text, watermark, signature, logo, deformed hands, extra fingers, extra limbs, plastic
waxy skin, airbrushed, HDR, over-sharpened, oversaturated, studio flash, cartoon,
anime, illustration, 3d render, CGI, doll face, oversmooth, blurry, low resolution,
modern cars, modern smartphones, wrong uniform, wrong medals
```

**Для видео (Kling/Runway/Luma negative):**
```
morphing, face distortion, warping background, extra people appearing, flickering,
text, watermark, camera shake glitch, speed ramp, cartoon style, oversaturated
```

---

## 5. Чек-лист реализма (проверять каждый сгенерированный кадр)

- [ ] **Руки:** пять пальцев, нормальные суставы. Если кадр с руками — генерируйте 3–4 варианта, бракуйте без жалости.
- [ ] **Ткань:** видны складки, швы, потёртости. Гладкая «новая» одежда выдаёт генерацию.
- [ ] **Кожа:** поры, лёгкая асимметрия лица, нос не идеален, зубы не голливудские.
- [ ] **Волосы:** отдельные выбившиеся пряди, а не монолитная масса.
- [ ] **Свет:** один источник, тени согласованы по направлению. Второй «студийный» блик — брак.
- [ ] **Фон:** не «замылен в ноль». В документальном реализме дальний план живёт: провода, столбы, чужие заборы, случайный прохожий спиной.
- [ ] **Эпоха:** в кадрах 1990-х нет пластиковых окон, спутниковых тарелок нового образца, современных машин, кроссовок с логотипами.
- [ ] **Медали:** планка с двумя рядами, читается как наградная, без выдуманных надписей крупным планом.
- [ ] **Кадр «не идеален»:** лёгкий наклон горизонта, обрезанная макушка, чуть промахнувшийся фокус — это добавляет достоверности. Идеальная композиция = реклама, не документалистика.

---

## 6. Что делает кадр «настоящим», а не «сгенерированным»

1. **Один сюжетный центр и немного случайного мусора вокруг.** Ведро, таз, велосипед у забора.
2. **Неидеальный свет.** Пятно солнца на половину лица, тень от ветки поперёк кадра.
3. **Движение в статике.** Пылинки в луче, пар над молоком, трава в расфокусе на переднем плане.
4. **Взгляд не в камеру.** Дети почти никогда не смотрят в объектив — они заняты делом.
5. **Мягкий провал в тенях.** Не «вытянутые» до серого тени, а честно тёмные.
