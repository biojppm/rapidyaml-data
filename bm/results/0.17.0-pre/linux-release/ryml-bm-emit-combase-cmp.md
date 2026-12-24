## emit benchmark: combase

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-combase-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-combase-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: combase

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-combase-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-combase-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-combase: MB/s](./ryml-bm-emit-combase-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-combase-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-combase: CPU time](./ryml-bm-emit-combase-cmp-cpu_time_ms.png)](./ryml-bm-emit-combase-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: combase                                    |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  987.82 |  99.95x | 9894.56% |        148.52 |       0.01x |     -99.00% |
| ryml.tree         |  929.94 |  94.09x | 9308.97% |        157.77 |       0.01x |     -98.94% |
| fyaml_str_reserve |   33.99 |   3.44x |  243.92% |       4316.23 |       0.29x |     -70.92% |
| fyaml_str         |   34.88 |   3.53x |  252.92% |       4206.12 |       0.28x |     -71.67% |
| fyaml_ostream     |   33.18 |   3.36x |  235.72% |       4421.58 |       0.30x |     -70.21% |
| yamlcpp_          |    9.88 |   1.00x |    0.00% |      14844.29 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

