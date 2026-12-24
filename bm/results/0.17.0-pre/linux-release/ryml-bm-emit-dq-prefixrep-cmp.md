## emit benchmark: dq-prefixrep

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefixrep-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefixrep-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefixrep

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefixrep-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefixrep-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep: MB/s](./ryml-bm-emit-dq-prefixrep-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefixrep-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep: CPU time](./ryml-bm-emit-dq-prefixrep-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-prefixrep-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                 emit benchmark: dq-prefixrep                                 |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  704.72 |   9.76x |  875.64% |          1.06 |       0.10x |     -89.75% |
| ryml.tree         |  951.29 |  13.17x | 1217.00% |          0.78 |       0.08x |     -92.41% |
| fyaml_str_reserve |   59.77 |   0.83x |  -17.26% |         12.48 |       1.21x |      20.86% |
| fyaml_str         |   59.51 |   0.82x |  -17.61% |         12.53 |       1.21x |      21.37% |
| fyaml_ostream     |   59.27 |   0.82x |  -17.95% |         12.59 |       1.22x |      21.87% |
| yamlcpp_          |   72.23 |   1.00x |    0.00% |         10.33 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

