import React from 'react'
import { DocsThemeConfig } from 'nextra-theme-docs'
import Link from '@mui/material/Link'
import List from '@mui/material/List'
import ListItem from '@mui/material/ListItem'
import Typography from '@mui/material/Typography'

const config: DocsThemeConfig = {
  logo: <span>California Courts Reports</span>,
  project: {
    link: 'https://github.com/saintus-create/documentation-starter-kit',
  },
  docsRepositoryBase: 'https://github.com/saintus-create/documentation-starter-kit/tree/main',
  footer: {
    text: 'California Courts Reports · Research catalogue and searchable source documents',
  },
  components: {
    h1: (props) => <Typography variant="h1" {...props} />,
    h2: (props) => <Typography variant="h2" {...props} />,
    h3: (props) => <Typography variant="h3" {...props} />,
    h4: (props) => <Typography variant="h4" {...props} />,
    h5: (props) => <Typography variant="h5" {...props} />,
    h6: (props) => <Typography variant="h6" {...props} />,
    p: (props) => <Typography variant="body1" component="p" {...props} />,
    a: (props) => <Link {...props} />,
    ul: (props) => <List component="ul" {...props} />,
    ol: (props) => <List component="ol" {...props} />,
    li: (props) => <ListItem component="li" {...props} />,
  },
}

export default config
