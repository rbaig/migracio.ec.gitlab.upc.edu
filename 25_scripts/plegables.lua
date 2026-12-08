--[[
plegables.lua — Exemples plegables i solucions sota l'enunciat (D-90).

1. Un div `.resposta` (dins d'un exemple `#tip-`) es converteix, a l'HTML, en un
   `<details>` plegat amb el resum «Mostra la solució», perquè l'estudiant pugui
   intentar l'exemple abans de veure'n la resposta. Al PDF, el contingut queda
   igual, sense el div (pilot de T1, 2026-10-09).
2. Cada enunciat `#exr-tN-<slug>` que té solució (`#sol-tN-<slug>` a
   `03_solucions/`, D-22) rep al final:
   - a l'HTML, la solució mateixa, plegada en un `<details>` «Mostra la solució»
     (l'«opció A» de l'usuari, 2026-10-09: les fonts no canvien i les pàgines
     S1–S9 continuen al llibre; decisió de l'usuari del 2026-12-08: a l'HTML es
     conserven);
   - al PDF, la remissió `@sol-tN-<slug>` («Solució N.M»), perquè la part
     «Solucions» va separada.
   Res d'això no s'escriu a mà a cap `.qmd`.

La còpia encastada és el contingut del callout de la solució sense el títol
(`## Solució: …`) ni la línia «**Enunciat**: @exr-…», que sota l'enunciat
sobren. Els identificadors de dins la còpia (una figura, un llistat) porten el
sufix `-encastat`, i les remissions de la còpia que hi apunten també: així no
n'hi ha cap de duplicat, i la remissió porta a la figura de la mateixa pàgina.

S'executa abans que Quarto analitzi el document (`at: pre-ast` a `_quarto.yml`):
més tard, els divs `#exr-` ja són nodes propis de Quarto, i el que s'hi afegeix
l'ha de resoldre el `crossref`.
]]

local SUFIX = "-encastat"

local solucions = nil   -- id del #sol- → contingut (Blocks) del callout

local function es_enunciat(b)
  -- «**Enunciat**: @exr-…», la remissió de la solució a l'enunciat
  return b.t == "Para" and b.content[1] and b.content[1].t == "Strong"
    and pandoc.utils.stringify(b.content[1]) == "Enunciat"
end

local function prepara(blocks)
  local resta = pandoc.Blocks({})
  for i, b in ipairs(blocks) do
    if not (i == 1 and b.t == "Header") and not es_enunciat(b) then
      resta:insert(b)
    end
  end
  -- Identificadors de dins la còpia: sufix, i les remissions de la còpia, al dia.
  local canvis = {}
  local function reanomena(el)
    if el.identifier and el.identifier ~= "" then
      canvis[el.identifier] = el.identifier .. SUFIX
      el.identifier = el.identifier .. SUFIX
      return el
    end
  end
  local div = pandoc.Div(resta):walk({
    Div = reanomena, Header = reanomena, CodeBlock = reanomena,
    Span = reanomena, Table = reanomena, Image = reanomena, Figure = reanomena,
  })
  div = div:walk({
    Cite = function(el)
      local canviat = false
      for _, c in ipairs(el.citations) do
        if canvis[c.id] then c.id = canvis[c.id]; canviat = true end
      end
      if canviat then
        el.content = pandoc.Inlines({ pandoc.Str("@" .. el.citations[1].id) })
        return el
      end
    end,
  })
  return div.content
end

local function carrega_solucions()
  if solucions then return end
  solucions = {}
  local dir = "."
  if quarto and quarto.project and quarto.project.directory then
    dir = quarto.project.directory
  end
  for i = 1, 9 do
    local f = io.open(dir .. "/03_solucions/S" .. i .. ".qmd", "r")
    if f then
      local text = f:read("a")
      f:close()
      local doc = pandoc.read(text, "markdown")
      doc:walk({
        Div = function(el)
          if el.identifier:match("^sol%-t%d+%-") then
            solucions[el.identifier] = el.content
          end
        end,
      })
    end
  end
end

function Div(el)
  if el.classes:includes("resposta") then
    if quarto.doc.is_format("html") then
      local blocks = { pandoc.RawBlock("html",
        '<details class="resposta"><summary>Mostra la solució</summary>') }
      for _, b in ipairs(el.content) do table.insert(blocks, b) end
      table.insert(blocks, pandoc.RawBlock("html", "</details>"))
      return blocks
    end
    return el.content
  end

  local tema, slug = el.identifier:match("^exr%-(t%d+)%-(.+)$")
  if tema then
    carrega_solucions()
    local sol = "sol-" .. tema .. "-" .. slug
    local contingut = solucions[sol]
    if not contingut then return nil end
    if quarto.doc.is_format("html") then
      el.content:insert(pandoc.RawBlock("html",
        '<details class="resposta solucio"><summary>Mostra la solució</summary>'))
      el.content:extend(prepara(contingut))
      el.content:insert(pandoc.RawBlock("html", "</details>"))
    else
      local cite = pandoc.Cite({ pandoc.Str("@" .. sol) },
        { pandoc.Citation(sol, "NormalCitation") })
      el.content:insert(pandoc.Para({ pandoc.Emph({ cite }) }))
    end
    return el
  end
end
