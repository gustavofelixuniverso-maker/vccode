-- LocalScript
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

-- Configurações
local COR = Color3.fromRGB(255, 255, 255)
local ESPESSURA = 2      -- espessura das linhas (px)
local TAMANHO = 10       -- comprimento de cada braço (px)
local ESPACO = 4         -- espaço vazio no centro (px)
local PONTO_CENTRAL = true

-- ScreenGui
local gui = Instance.new("ScreenGui")
gui.Name = "Mira"
gui.IgnoreGuiInset = true   -- centraliza de verdade, ignorando a barra superior
gui.ResetOnSpawn = false
gui.Parent = playerGui

-- Função auxiliar para criar cada linha
local function criarLinha(tamanho, posicao)
	local f = Instance.new("Frame")
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	f.Size = UDim2.fromOffset(tamanho.X, tamanho.Y)
	f.Position = UDim2.new(0.5, posicao.X, 0.5, posicao.Y)
	f.BackgroundColor3 = COR
	f.BorderSizePixel = 0
	f.Parent = gui
	return f
end

local deslocamento = ESPACO + TAMANHO / 2

criarLinha(Vector2.new(ESPESSURA, TAMANHO), Vector2.new(0, -deslocamento)) -- cima
criarLinha(Vector2.new(ESPESSURA, TAMANHO), Vector2.new(0, deslocamento))  -- baixo
criarLinha(Vector2.new(TAMANHO, ESPESSURA), Vector2.new(-deslocamento, 0)) -- esquerda
criarLinha(Vector2.new(TAMANHO, ESPESSURA), Vector2.new(deslocamento, 0))  -- direita

if PONTO_CENTRAL then
	criarLinha(Vector2.new(ESPESSURA, ESPESSURA), Vector2.new(0, 0))
end
