module github.com/echocat/slf4g/platform/windows/eventlog

go 1.26.0

replace (
	github.com/echocat/slf4g => ../../../
	github.com/echocat/slf4g/native => ../../../native
)

require (
	github.com/echocat/slf4g v0.0.0
	github.com/echocat/slf4g/native v0.0.0
)

require golang.org/x/sys v0.51.0 // indirect
