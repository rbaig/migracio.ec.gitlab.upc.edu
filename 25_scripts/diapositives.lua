--[[
diapositives.lua — La part «Diapositives» del llibre, només a l'HTML (D-131).

Les pàgines de `05_diapositives/llibre/` presenten les diapositives de cada tema a l'HTML
(la presentació incrustada i els enllaços a l'HTML i al PDF), i no tenen sentit en paper.
Un llibre de Quarto no admet una llista de capítols per format, i embolcallar-les amb
`.content-visible when-format="html"` no n'hi ha prou: el títol del capítol i el de la part
continuarien al PDF (com a «📑 Continguts», D-101).

Al PDF, Quarto ajunta tots els capítols en un sol document: cada capítol comença amb un
comentari `quarto-file-metadata` (el nom del fitxer, en base64), i cada part, amb un div
`.quarto-book-part`. El filtre en treu el div de la part «Diapositives» i tot el que hi ha des
del primer capítol de `05_diapositives/` fins al capítol següent de fora d'aquest directori.
]]

local DIRECTORI = "^05_diapositives/"
local PART = "Diapositives"

local function fitxer(b)
  if b.t ~= "RawBlock" then return nil end
  local b64 = b.text:match("^<!%-%- quarto%-file%-metadata: (%S+) %-%->$")
  if not b64 then return nil end
  local ok, meta = pcall(function() return quarto.json.decode(quarto.base64.decode(b64)) end)
  if ok and meta then return meta.bookItemFile end
  return nil
end

function Pandoc(doc)
  if quarto.doc.is_format("html") then return nil end
  local resta, salta = pandoc.Blocks({}), false
  for _, b in ipairs(doc.blocks) do
    local f = fitxer(b)
    if f then salta = f:match(DIRECTORI) ~= nil end
    local es_part = b.t == "Div" and b.classes:includes("quarto-book-part")
      and pandoc.utils.stringify(b) == PART
    if not salta and not es_part then resta:insert(b) end
  end
  doc.blocks = resta
  return doc
end
