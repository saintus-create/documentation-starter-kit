import { SkipNavLink } from 'nextra-theme-docs/components'
import { Html, Head, Main, NextScript } from 'next/document'

export default function Document() {
  return (
    <Html lang="en">
      <Head />
      <body>
        <SkipNavLink />
        <Main />
        <NextScript />
      </body>
    </Html>
  )
}
