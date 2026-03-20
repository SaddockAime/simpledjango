# andasy.hcl app configuration file generated for testdjango on Friday, 20-Mar-26 18:40:57 SAST
#
# See https://github.com/quarksgroup/andasy-cli for information about how to use this file.

app_name = "testdjango"

app {

  env = {}

  port = 8080

  primary_region = "kgl"

  compute {
    cpu      = 1
    memory   = 256
    cpu_kind = "shared"
  }

  process {
    name = "testdjango"
  }

}
