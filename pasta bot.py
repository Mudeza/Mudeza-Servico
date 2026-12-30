import random
import asyncio
from twitchio.ext import commands
import time

# 📺 CANAL
CHANNEL = "mudz4"
TOKEN = "oauth:seu_token_aqui"  # ← coloque seu token aqui

modo = "lumi"
historico = []

caos = 0
energia = 50
vibe = "neutro"
evento_caos_ativo = False
cooldowns = {}


# 🧠 anti-flood simples
def pode_falar(user, tempo=3):
    agora = time.time()
    if user in cooldowns and agora - cooldowns[user] < tempo:
        return False
    cooldowns[user] = agora
    return True


# 🌙 LYRA
def resposta_lyra():
    return random.choice([
        "isso parece um ponto de virada… 🌙",
        "há padrões se formando aqui…",
        "essa escolha pode mudar tudo",
        "observando… isso não é aleatório",
        "calma… ainda não é o fim dessa história"
    ])


# 💙 LUMI
def resposta_lumi():
    return random.choice([
        "CHAT EU TO EM CHOQUE 😭",
        "isso aqui virou caos total KKKK",
        "EU SABIA QUE IA DAR RUIM",
        "isso foi absurdo nível CLIP",
        "energia de caos detectada"
    ])


# 🪐 DIMENSÃO
def frase_dimensao():
    return random.choice([
        "🪐 nova dimensão iniciada… Mudeza e Órbitas",
        "🌌 transição completa… Órbitas conectadas",
        "✨ nova dimensão aberta… tudo pode mudar",
        "🛰️ sinal estabilizado… sincronia ativa",
        "🌙 mudança de dimensão detectada"
    ])


# 💬 MEMES
def responder_memes(msg):
    memes = [
        (["morri", "morte"], "💀 aquilo que não me mata... me dá XP"),
        (["truco"], "🃏 TRUCO, LADRÃO!"),
        (["mago"], "🧙‍♂️ CONHEÇA O MAGO E SEUS PODERES!!!"),
        (["creeper"], "💥 creeperrrr… AWW MAN"),
        (["enderman"], "👁️ euuuu nem olhei pra eleeeeee aaaaaaaaa"),
        (["perdida"], "🌀 gente... me perdi"),
        (["calma"], "CALMA MEU CAMPEÃO, você não andou nem 2 metros"),
        (["caos"], "💥 o caos sempre foi o plano"),
        (["bugou"], "🧠 buguei legal agora"),
        (["ganhei"], "✨ evolução de personagem"),
        (["perdi"], "🌀 roteiro não tava do meu lado"),
        (["rpg"], "☝️🤓 eu gosto de RPG do Celbit"),
        (["boss"], "⚔️ isso aqui parece batalha final"),
        (["ideia"], "🧠 isso pode dar MUITO errado"),
        (["nerd"], "🤓 ser nerd é super daora"),
        (["final"], "🌊 você já estava marcado desde o início"),
        (["musica", "music"], "🎧 I LOVE MUSIC"),

        # ✨ novos memes
        (["oie", "oii", "oi oi"], "💅 oii diva 💅"),
        (["tanto faz"], "😐 cê que sabe"),
        (["foco"], "🎯 foco… foco… não consigo"),
        (["vicio", "vício"], "💀 não é vício… é dedicação"),
        (["oxe", "ué"], "🤨"),
        (["???"], "😐 d gue?"),
    ]

    respostas = []

    for palavras, resposta in memes:
        if any(p in msg for p in palavras):
            respostas.append(resposta)

    if respostas:
        return random.choice(respostas)

    # 🌙 MEMES RAROS (CHANCE BAIXA)
    if random.randint(1, 18) == 1:
        return random.choice([
            "🌙 Lyra: isso não deveria existir aqui…",
            "💙 Lumi: chat tá instável demais hoje",
            "🪐 órbita fora de sincronização",
            "⚠️ fragmento de dimensão detectado",
            "🧠 algo está observando o chat…"
        ])

    return None


# 🤖 BOT — classe única com tudo dentro
class Bot(commands.Bot):

    def __init__(self):
        super().__init__(
            token=TOKEN,
            prefix="!",
            initial_channels=[CHANNEL]
        )

    async def event_ready(self):
        print(f"🤖 Bot online como {self.nick}")

    async def event_message(self, message):
        if message.echo:
            return

        msg = message.content.lower()

        global caos, energia, vibe, evento_caos_ativo

        # 🔥 sistema caos
        if any(p in msg for p in ["morte", "caos", "bugou", "creeper", "mago", "boss"]):
            caos += 5
            energia += 2

        if any(p in msg for p in ["triste", "cansado", "calma"]):
            caos -= 3
            energia -= 2

        caos = max(0, min(caos, 100))
        energia = max(0, min(energia, 100))

        vibe = "caótico" if caos >= 80 else "instável" if caos >= 50 else "neutro"

        # FIX: reseta evento quando caos cai abaixo de 100
        if caos < 100:
            evento_caos_ativo = False

        if caos == 100 and not evento_caos_ativo:
            evento_caos_ativo = True
            await message.channel.send("💥 COLAPSO TOTAL DO CHAT 💥")

        historico.append(msg)
        if len(historico) > 10:
            historico.pop(0)

        # 🧠 anti spam
        user = message.author.name
        if not pode_falar(user):
            return

        # 🎭 personagem
        if modo == "lyra":
            personagem = "🌙 Lyra: padrões quebrando..." if caos >= 70 else resposta_lyra()
        else:
            personagem = "💙 Lumi: CAOS ABSOLUTO KKKK" if caos >= 70 else resposta_lumi()

        if "boss" in msg or "difícil" in msg:
            await message.channel.send(personagem)

        if "triste" in msg or "cansado" in msg:
            await message.channel.send("💜 respira um pouco…")

        if "ganhei" in msg or "venci" in msg:
            await message.channel.send("✨ evento canônico confirmado")

        if random.randint(1, 30) == 1:
            await message.channel.send("🌙 Lyra: algo está diferente nessa dimensão…")

        # FIX: bloco de memes agora está corretamente dentro do método
        resposta = responder_memes(msg)
        if resposta:
            await message.channel.send(resposta)

        # 🌙 EVENTO RARO (OBSESSÃO)
        if ("obsessao" in msg or "obsessão" in msg) and random.randint(1, 25) == 1:
            await message.channel.send(random.choice([
                "🌙 meus poderes voltaram… (nova obsessão ativada)",
                "💙 Lumi: isso não era pra acontecer...",
                "🪐 Lyra: já vi isso antes…",
                "⚠️ instabilidade detectada na dimensão",
                "💫 memória fragmentada ativada"
            ]))

        await self.handle_commands(message)

    # 🔄 comandos base
    @commands.command(name="set_modo")  # FIX: renomeado para não conflitar com variável global 'modo'
    async def set_modo(self, ctx, tipo: str):
        global modo
        modo = tipo.lower()
        await ctx.send(f"modo alterado para {modo} ✨")

    @commands.command()
    async def lyra(self, ctx):
        await ctx.send(resposta_lyra())

    @commands.command()
    async def lumi(self, ctx):
        await ctx.send(resposta_lumi())

    @commands.command()
    async def roll(self, ctx):
        await ctx.send(f"🎲 {random.randint(1, 20)}")

    @commands.command()
    async def orbita(self, ctx):
        await ctx.send("🪐 vocês são as Órbitas…")

    @commands.command()
    async def help(self, ctx):
        await ctx.send("📖 !set_modo !lyra !lumi !roll !orbita | !painel0")

    @commands.command()
    async def painel0(self, ctx):
        await ctx.send(
            f"📜 PAINEL PRINCIPAL || 🌪️ vibe: {vibe} | caos: {caos} || "
            "1️⃣ !painel1 sistema || 2️⃣ !painel2 chat || 3️⃣ !status"
        )

    @commands.command()
    async def painel1(self, ctx):
        estado = "instável" if caos >= 70 else "estável"
        await ctx.send(
            f"📜 PAINEL 1 || estado: {estado} || Lyra observação / Lumi caos"
        )

    @commands.command()
    async def painel2(self, ctx):
        intensidade = "ALTA" if caos >= 70 else "normal"
        await ctx.send(
            f"📜 PAINEL 2 || intensidade: {intensidade} || memes + eventos ativos"
        )

    @commands.command()
    async def status(self, ctx):
        modo_real = "LYRA 🌙" if modo == "lyra" else "LUMI 💙"
        await ctx.send(
            f"📊 STATUS || caos: {caos} | energia: {energia} | vibe: {vibe} | modo: {modo_real}"
        )


# 🚀 RUN
if __name__ == "__main__":
    async def main():
        bot = Bot()
        await bot.start()

    asyncio.run(main())
