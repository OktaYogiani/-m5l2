from config import *
from logic import *
import discord
from discord.ext import commands
from config import TOKEN

# Menginisiasi pengelola database
manager = DB_Map("database.db")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot started")

@bot.command()
async def start(ctx: commands.Context):
    await ctx.send(f"Halo, {ctx.author.name}. Masukkan !help_me untuk mengeksplorasi daftar perintah yang tersedia")

@bot.command()
async def help_me(ctx: commands.Context):
    await ctx.send(
        "Daftar perintah:\n"
        "!start - Memulai bot\n"
        "!help_me - Menampilkan daftar perintah\n"
        "!show_city <nama_kota> - Menampilkan peta dengan kota yang ditentukan\n"
        "!show_my_cities - Menampilkan peta dengan kota-kota yang Anda simpan\n"
        "!remember_city <nama_kota> - Menyimpan kota ke memori Anda"
    )

@bot.command()
async def show_city(ctx: commands.Context, *, city_name=""):
    if not city_name:
        await ctx.send("Format salah. Silakan masukkan nama kota dalam bahasa Inggris, dengan spasi setelah perintah.")
        return
    manager.create_graph(f'{ctx.author.id}.png', [city_name])  # Membuat peta untuk kota yang diberikan
    await ctx.send(file=discord.File(f'{ctx.author.id}.png'))

@bot.command()
async def show_my_cities(ctx: commands.Context):
    cities = manager.select_cities(ctx.author.id)  # Mengambil daftar kota yang disimpan oleh pengguna

    if cities:
        manager.create_graph(f'{ctx.author.id}_cities.png', cities)
        await ctx.send(file=discord.File(f'{ctx.author.id}_cities.png'))
    else:
        await ctx.send("Belum ada kota yang kamu simpan.")


@bot.command()
async def remember_city(ctx: commands.Context, *, city_name=""):
    if manager.add_city(ctx.author.id, city_name):  # Memeriksa apakah kota ada dalam database; jika ya, menambahkannya ke memori pengguna
        await ctx.send(f'Kota {city_name} telah berhasil disimpan!')
    else:
        await ctx.send("Format tidak benar. Silakan masukkan nama kota dalam bahasa Inggris, dengan spasi setelah perintah.")

if __name__ == "__main__":
    bot.run(TOKEN)