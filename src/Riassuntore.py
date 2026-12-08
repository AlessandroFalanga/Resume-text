# ================================================
# RIASSUNTORE DI TESTO
# Autore: Assistente AI
# Descrizione: Questo script crea un riassunto estraendo le frasi più importanti
#             basandosi sulla frequenza delle parole significative.
# ================================================

# import librerie

import re  # Per operazioni con espressioni regolari (ricerca/divisione testo)
from collections import Counter  # Per contare la frequenza delle parole
import heapq  # Per trovare le frasi con punteggio più alto

# definizione classe principale
# la classe implementa un algoritmo di riassunto basandosi sull'estrazioni delle frasi
# non usa Ai ma trattasi di un modello statistico.

class SimpleSummarizer:
 
    
    def __init__(self):
        
        # Metodo costruttore: inizializza l'oggetto riassuntore.
        # Qui definiamo le 'stop words' (parole comuni da ignorare).
       
        self.stop_words = set([
            # Articoli determinativi e indeterminativi
            'il', 'lo', 'la', 'i', 'gli', 'le', 'un', 'uno', 'una',
            
            # Preposizioni
            'di', 'a', 'da', 'in', 'con', 'su', 'per', 'tra', 'fra',
            
            # Congiunzioni
            'e', 'ma', 'o', 'se', 'perché', 'che', 'come',
            
            # Avverbi e pronomi
            'quando', 'dove', 'cui', 'non', 'anche', 'più', 'solo',
            
            # Verbi ausiliari comuni
            'è', 'sono', 'ha', 'hanno', 'era', 'erano',
            
            # Dimostrativi
            'questo', 'questa', 'quello', 'quella', 'ciò',
            
            # Altri termini comuni
            'altro', 'altra', 'molto', 'tanto', 'qualche'
        ])
        # Usiamo un set() perché la ricerca in un set è più veloce che in una lista
    
    # ================================================
    # METODO PER CREARE IL RIASSUNTO
    # ================================================
    def summarize(self, text, num_sentences=3):
        
        # funzione che crea un riassunto del testo estraendo le frasi più importanti.
        # Parametri (input della funzione):
        # - text: str -> il testo completo da riassumere
        # - num_sentences: int -> quante frasi includere nel riassunto (default: 3)
        # Ritorna (output della funzione):
        #- str -> il riassunto generato
       
        # PASSO 1: DIVIDERE IL TESTO IN FRASI
        # Usiamo un'espressione regolare per trovare i punti di divisione
        # r'[.!?]+' significa: cerca uno o più caratteri tra . ! ?
        # Questo gestisce casi come "Ciao! Come stai?? Bene."

        sentences = re.split(r'[.!?]+', text)
        
        # Pulisci le frasi: rimuovi spazi extra e mantieni solo frasi lunghe
        # (frasi con meno di 10 caratteri probabilmente non sono utili)
        sentences = [
            s.strip()  # Rimuove spazi all'inizio e fine
            for s in sentences  # Per ogni frase trovata
            if len(s.strip()) > 10  # Tieni solo se ha più di 10 caratteri (dopo pulizia)
        ]
        
        # PASSO 2: TROVARE TUTTE LE PAROLE DEL TESTO
        # r'\b\w+\b' significa: trova sequenze di caratteri di parola tra confini di parola
        # \b = confine di parola (inizio/fine), \w+ = uno o più caratteri alfanumerici
        # .lower() rende tutto minuscolo per uniformità
        all_words = re.findall(r'\b\w+\b', text.lower())
        
        # Filtra le parole: rimuovi stop words e parole troppo corte
        meaningful_words = [
            word  # La parola corrente
            for word in all_words  # Per ogni parola nel testo
            if word not in self.stop_words  # Se NON è una stop word
            and len(word) > 2  # E se ha più di 2 lettere (esclude "e", "o", etc.)
        ]
       
        # PASSO 3: CONTARE QUANTE VOLTE OGNI PAROLA APPARE
        # Counter() crea un dizionario che conta le occorrenze
        # Esempio: {"importante": 5, "studio": 3, ...}
        word_frequencies = Counter(meaningful_words)
        

        # PASSO 4: CALCOLARE IL PUNTEGGIO DI OGNI FRASE
        # Creiamo un dizionario per salvare i punteggi
        # Chiave: indice della frase, Valore: punteggio
        sentence_scores = {}
        
        # Scorriamo tutte le frasi con il loro indice (posizione)
        for i, sentence in enumerate(sentences):
            score = 0  # Inizializza il punteggio di questa frase
            
            # Trova tutte le parole in questa frase specifica
            sentence_words = re.findall(r'\b\w+\b', sentence.lower())
            
            # Per ogni parola nella frase
            for word in sentence_words:
                # Se la parola è significativa (è nel nostro conteggio)
                if word in word_frequencies:
                    # Aggiungi il punteggio: più la parola è frequente, più vale
                    score += word_frequencies[word]
            
            # Normalizza il punteggio: dividi per il numero di parole nella frase
            # +1 evita la divisione per zero se la frase è vuota
            sentence_scores[i] = score / (len(sentence_words) + 1)
        
     
        # PASSO 5: SELEZIONARE LE FRASI MIGLIORI
        # Usiamo heapq.nlargest per trovare le N frasi con punteggio più alto
        # Prendiamo il minimo tra num_sentences e len(sentences) per evitare errori
        num_to_select = min(num_sentences, len(sentences))
        
        # nlargest restituisce una lista di (indice, punteggio) delle frasi migliori
        top_sentences = heapq.nlargest(
            num_to_select,  # Quanti elementi prendere
            sentence_scores.items(),  # Gli elementi da valutare (coppie indice-punteggio)
            key=lambda x: x[1]  # Ordina per punteggio (secondo elemento della coppia)
        )
        # lambda x: x[1] è una funzione anonima che dice: per ogni elemento x,
        # prendi x[1] (cioè il punteggio) come criterio di ordinamento
        
   
        # PASSO 6: ORDINARE LE FRASI NELL'ORDINE ORIGINALE
        # Le frasi selezionate sono ordinate per punteggio, ma noi le vogliamo
        # nell'ordine in cui appaiono nel testo originale
        top_sentences.sort(key=lambda x: x[0])  # Ordina per indice (primo elemento)
        
        # --------------------------------------------------
        # PASSO 7: COSTRUIRE IL RIASSUNTO FINALE
        # --------------------------------------------------
        # Creiamo una lista con il testo delle frasi selezionate
        summary_sentences = [
            sentences[index]  # Prendi il testo della frase
            for index, _ in top_sentences  # Per ogni indice (ignoriamo il punteggio con _)
        ]
        
        # Unisci le frasi con uno spazio e aggiungi un punto finale
        summary = ' '.join(summary_sentences) + '.'
        
        return summary  # Restituisce il riassunto finale


# FUNZIONE PRINCIPALE DEL PROGRAMMA

def main():
    
    # Stampiamo un'intestazione decorativa
    print("=" * 50)
    print("RIASSUNTORE DI TESTO SEMPLIFICATO")
    print("=" * 50)
    print("Questo programma crea un riassunto estraendo le frasi più importanti.")
    print("=" * 50)

    # PASSO 1: CREARE L'OGGETTO RIASSUNTORE
  
    summarizer = SimpleSummarizer()  # Istanzia la classe che abbiamo definito
    print("\n✅ Riassuntore inizializzato e pronto!")
    
    # --------------------------------------------------
    # PASSO 2: CHIEDERE IL TESTO ALL'UTENTE
    # --------------------------------------------------
    print("\n" + "-" * 50)
    print("INSERISCI IL TESTO DA RIASSUMERE:")
    print("(Premi Invio due volte per terminare l'inserimento)")
    print("-" * 50)
    
    lines = []  # Lista per raccogliere le righe di testo
    
    # Ciclo per leggere più righe di testo
    while True:
        line = input()  # Legge una riga di input dall'utente
        
        if line == "":  # Se la riga è vuota (doppio Invio)
            break  # Esci dal ciclo
        
        lines.append(line)  # Aggiungi la riga alla lista
    
    # Unisci tutte le righe in un unico testo
    text = '\n'.join(lines)
    
    # PASSO 3: VERIFICARE CHE IL TESTO NON SIA VUOTO
    if not text.strip():  # .strip() rimuove spazi: se dopo non c'è nulla...
        print("\n❌ Errore: Non hai inserito alcun testo!")
        return  # Termina la funzione
    
    # PASSO 4: CHIEDERE QUANTE FRASI NEL RIASSUNTO
    print("\n" + "-" * 50)
    print("OPZIONI DEL RIASSUNTO:")
    print("-" * 50)
    
    try:
        # Chiedi all'utente quante frasi vuole nel riassunto
        num_sentences = int(input("Quante frasi vuoi nel riassunto? (default: 3): ") or "3")
        
        # Controllo di validità: almeno 1 frase, massimo 10
        if num_sentences < 1:
            print("⚠  Imposto automaticamente a 1 frase (minimo)")
            num_sentences = 1
        elif num_sentences > 10:
            print("⚠  Imposto automaticamente a 10 frasi (massimo)")
            num_sentences = 10
            
    except ValueError:  # Se l'utente non inserisce un numero
        print("⚠  Input non valido. Uso il valore predefinito: 3 frasi")
        num_sentences = 3
    
    # PASSO 5: GENERARE IL RIASSUNTO

    print("\n" + "=" * 50)
    print("⏳ GENERAZIONE RIASSUNTO IN CORSO...")
    print("=" * 50)
    
    # Chiama il metodo summarize passando testo e numero di frasi
    summary = summarizer.summarize(text, num_sentences)
    
    # PASSO 6: MOSTRARE I RISULTATI

    print("\n" + "=" * 50)
    print("📋 RIASSUNTO GENERATO:")
    print("=" * 50)
    print(summary)  # Stampa il riassunto
    print("=" * 50)
    

    # PASSO 7: MOSTRARE STATISTICHE

    print("\n" + "-" * 50)
    print("📊 STATISTICHE:")
    print("-" * 50)
    
    # Calcola statistiche utili
    original_words = len(text.split())  # split() divide per spazi
    summary_words = len(summary.split())
    
    # Evita divisione per zero
    if original_words > 0:
        reduction_percent = 100 - (summary_words / original_words * 100)
    else:
        reduction_percent = 0
    
    # Stampa le statistiche formattate
    print(f"Testo originale: {original_words} parole")
    print(f"Riassunto: {summary_words} parole")
    print(f"Frasi nel riassunto: {num_sentences}")
    print(f"Riduzione: {reduction_percent:.1f}%")
    
    # --------------------------------------------------
    # PASSO 8: OFFRIRE DI SALVARE IL RIASSUNTO
    # --------------------------------------------------
    print("\n" + "-" * 50)
    save_choice = input("Vuoi salvare il riassunto su file? (s/n): ").strip().lower()
    
    if save_choice == 's':
        filename = input("Nome del file (senza estensione): ").strip()
        
        # Se l'utente non inserisce un nome, usiamo un default
        if not filename:
            filename = "riassunto"
        
        # Aggiungi estensione .txt se non c'è già
        if not filename.endswith('.txt'):
            filename += '.txt'
        
        try:
            # Apri il file in modalità scrittura ('w')
            with open(filename, 'w', encoding='utf-8') as file:
                # Scrivi un'intestazione
                file.write("=" * 50 + "\n")
                file.write("RIASSUNTO GENERATO AUTOMATICAMENTE\n")
                file.write("=" * 50 + "\n\n")
                
                # Scrivi le statistiche
                file.write("STATISTICHE:\n")
                file.write(f"- Parole originali: {original_words}\n")
                file.write(f"- Parole riassunto: {summary_words}\n")
                file.write(f"- Riduzione: {reduction_percent:.1f}%\n\n")
                
                # Scrivi il riassunto
                file.write("TESTO RIASSUNTO:\n")
                file.write("=" * 50 + "\n")
                file.write(summary + "\n")
                file.write("=" * 50 + "\n\n")
                
                # Opzionale: aggiungi un estratto del testo originale
                file.write("ESTRATTO TESTO ORIGINALE (prime 500 caratteri):\n")
                file.write("=" * 50 + "\n")
                file.write(text[:500] + ("..." if len(text) > 500 else "") + "\n")
            
            print(f"\n✅ Riassunto salvato con successo in: {filename}")
            
        except Exception as e:
            print(f"\n❌ Errore nel salvataggio: {e}")


# PUNTO DI INGRESSO DEL PROGRAMMA
if __name__ == "__main__":
    """
    Questo blocco viene eseguito solo se lo script è avviato direttamente,
    non se è importato come modulo in un altro script.
    """
    
    try:
        main()  # Chiama la funzione principale
    except KeyboardInterrupt:
        # Gestisce l'interruzione con Ctrl+C
        print("\n\n⏹  Programma interrotto dall'utente.")
    except Exception as e:
        # Gestisce altri errori inaspettati
        print(f"\n❌ Errore imprevisto: {e}")
        print("Riavvio il programma...")
        main()  # Prova a riavviare