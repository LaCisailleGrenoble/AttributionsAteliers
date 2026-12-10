def print_infos(ateliers,partiicpantes) :

print("\n===== CAPACITES =====")

for atelier in ateliers:
    print(
        f"{atelier.name!r:40} "
        f"capacity={atelier.real_capacity!r} "
        f"type={type(atelier.real_capacity)}"
    )

print("=====================\n")


def confirm_mail_sending():
    root = tk.Tk()
    root.withdraw()

    result = messagebox.askyesno(
        "Confirmation d'envoi",
        "Les mails vont être envoyés.\n\n"
        "Veux-tu vraiment lancer l'envoi ?"
    )

    root.destroy()

    return result
