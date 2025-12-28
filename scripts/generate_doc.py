from src.document.builder import DocumentBuilder
from src.verification.context import VerificationContext


def main():
    ctx = VerificationContext.sample()

    builder = DocumentBuilder(
    project=ctx.project,
    partner=ctx.partner,
    contract=ctx.contract,
)


    builder.build("output.docx")

    print("✅ Document generated: output.docx")


if __name__ == "__main__":
    main()
