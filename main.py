import Link from "next/link";

const secoes = [
  {
    nome: "Livros",
    descricao: "Explore nosso catálogo de livros.",
    href: "/livros",
  },
  {
    nome: "Autores",
    descricao: "Conheça os autores das obras.",
    href: "/autores",
  },
  {
    nome: "Editoras",
    descricao: "Conheça as editoras cadastradas.",
    href: "/editoras",
  },
  {
    nome: "Categorias",
    descricao: "Encontre livros por categoria.",
    href: "/categorias",
  },
];

export default function Home() {
  return (
    <main className="min-h-screen bg-slate-100 text-slate-900">
      <header className="bg-slate-900 px-6 py-10 text-white">
        <p className="text-sm font-semibold text-blue-300">
          BIBLIOTECA DIGITAL
        </p>

        <h1 className="mt-3 text-4xl font-bold">
          Biblioteca Next
        </h1>

        <p className="mt-3 text-slate-300">
          Conhecimento, histórias e descobertas em um só lugar.
        </p>
      </header>

      <section className="mx-auto max-w-5xl px-6 py-10">
        <h2 className="text-2xl font-bold">
          Explore nossa biblioteca
        </h2>

        <p className="mt-2 text-slate-600">
          Escolha uma seção para começar.
        </p>

        <div className="mt-6 grid gap-5 sm:grid-cols-2">
          {secoes.map((secao) => (
            <Link
              key={secao.href}
              href={secao.href}
              className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-lg"
            >
              <h3 className="text-xl font-bold">
                {secao.nome}
              </h3>

              <p className="mt-2 text-slate-600">
                {secao.descricao}
              </p>

              <span className="mt-4 inline-block font-semibold text-blue-700">
                Acessar seção →
              </span>
            </Link>
          ))}
        </div>
      </section>

      <footer className="py-6 text-center text-sm text-slate-500">
        Biblioteca Next — Projeto acadêmico
      </footer>
    </main>
  );
}

import Link from "next/link";

type Item = {
  nome: string;
  descricao: string;
};

type Props = {
  titulo: string;
  descricao: string;
  itens: Item[];
};

export default function PaginaCatalogo({
  titulo,
  descricao,
  itens,
}: Props) {
  return (
    <main className="min-h-screen bg-slate-100 text-slate-900">
      <header className="bg-slate-900 px-6 py-8 text-white">
        <Link
          href="/"
          className="text-sm text-blue-300 hover:underline"
        >
          ← Voltar ao início
        </Link>

        <h1 className="mt-4 text-3xl font-bold">
          {titulo}
        </h1>

        <p className="mt-2 text-slate-300">
          {descricao}
        </p>
      </header>

      <section className="mx-auto max-w-5xl px-6 py-10">
        <h2 className="text-xl font-semibold">
          Catálogo
        </h2>

        <div className="mt-5 grid gap-4 sm:grid-cols-2">
          {itens.map((item) => (
            <article
              key={item.nome}
              className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <h3 className="text-lg font-bold">
                {item.nome}
              </h3>

              <p className="mt-2 text-slate-600">
                {item.descricao}
              </p>
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}


import PaginaCatalogo from "@/components/PaginaCatalogo";

export default function Livros() {
  return (
    <PaginaCatalogo
      titulo="Livros"
      descricao="Descubra histórias e novos conhecimentos."
      itens={[
        {
          nome: "Dom Casmurro",
          descricao: "Machado de Assis — Romance",
        },
        {
          nome: "O Pequeno Príncipe",
          descricao: "Antoine de Saint-Exupéry — Literatura",
        },
        {
          nome: "1984",
          descricao: "George Orwell — Ficção distópica",
        },
        {
          nome: "A Ilha do Tesouro",
          descricao: "Robert Louis Stevenson — Aventura",
        },
      ]}
    />
  );
}


import PaginaCatalogo from "@/components/PaginaCatalogo";

export default function Autores() {
  return (
    <PaginaCatalogo
      titulo="Autores"
      descricao="Conheça os escritores por trás das histórias."
      itens={[
        {
          nome: "Machado de Assis",
          descricao: "Escritor brasileiro.",
        },
        {
          nome: "George Orwell",
          descricao: "Escritor britânico.",
        },
        {
          nome: "Clarice Lispector",
          descricao: "Escritora e jornalista.",
        },
      ]}
    />
  );
}

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

produtos = []
contador_id = 1


class Produto(BaseModel):
    nome: str
    categoria: str
    preco: float
    quantidade: int


@app.post("/produtos")
def cadastrar_produto(produto: Produto):
    global contador_id

    novo_produto = {
        "id": contador_id,
        "nome": produto.nome,
        "categoria": produto.categoria,
        "preco": produto.preco,
        "quantidade": produto.quantidade
    }

    produtos.append(novo_produto)
    contador_id += 1

    return novo_produto


@app.get("/produtos")
def listar_produtos():
    return produtos


@app.get("/produtos/{id}")
def consultar_produto(id: int):
    for produto in produtos:
        if produto["id"] == id:
            return produto

    raise HTTPException(
        status_code=404,
        detail="Produto não encontrado"
    )