import asyncio
import json
import signal

from poke_env.player import RandomPlayer
from poke_env import AccountConfiguration, ShowdownServerConfiguration

def get_login_info():
    with open('login_cred.json', 'r') as f:
        return json.load(f)


async def main():
    login_cred = get_login_info()[0]

    # We create a random player
    player = RandomPlayer(
        account_configuration=AccountConfiguration(login_cred['username'], login_cred['password']),
        server_configuration=ShowdownServerConfiguration,
        battle_format="gen9randombattle",  # Optional: specify a battle format
    )

    print(f"Bot started as {login_cred['username']}. Waiting for challenges...")
    
    # Keep accepting challenges indefinitely
    while True:
        try:
            # Accept any challenge (from any user, any format)
            # The 1 means we accept 1 challenge at a time
            await player.accept_challenges(None, 10)
            
            # After a battle ends, wait a bit before checking for more challenges
            await asyncio.sleep(1)
            
        except asyncio.CancelledError:
            print("Shutting down...")
            break
        except Exception as e:
            print(f"Error occurred: {e}")
            await asyncio.sleep(5)  # Wait before retrying


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBot stopped by user.")