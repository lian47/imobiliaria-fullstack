from database import get_connection, create_database

def popular_banco():
    create_database()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM imoveis")
    if cursor.fetchone()[0] > 0:
        print("O banco já possui imóveis cadastrados.")
        conn.close()
        return
    imoveis_exemplo = [
        ("Casa Moderna em Condomínio", "3 quartos sendo 1 suíte, quintal amplo e churrasqueira.", "Venda", "Casa",
         "Fazenda Rio Grande", "Eucaliptos", 480000.0, 3, 2, 120.0,
         "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800"),
        ("Apartamento Próximo ao Terminal", "Ótima localização, sacada com churrasqueira e 1 vaga.", "Venda",
         "Apartamento", "Fazenda Rio Grande", "Centro", 265000.0, 2, 1, 58.0,
         "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800"),
        ("Sobrado Alto Padrão", "Acabamento em porcelanato, terraço gourmet e garagem para 2 carros.", "Venda",
         "Sobrado", "Curitiba", "Água Verde", 890000.0, 3, 3, 165.0,
         "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800"),
        ("Kitnet Mobiliada para Estudantes", "Pronta para morar, água e internet inclusas no condomínio.", "Aluguel",
         "Apartamento", "Curitiba", "Portão", 1350.0, 1, 1, 32.0,
         "https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800")
    ]

    cursor.executemany("""
        INSERT INTO imoveis (titulo, descricao, tipo_negocio, tipo_imovel, cidade, endereco, preco, quartos, banheiros, area, imagem)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, imoveis_exemplo)

    conn.commit()
    conn.close()
    print("Imóveis de exemplo cadastrados com sucesso!")

if __name__ == "__main__":
    popular_banco()