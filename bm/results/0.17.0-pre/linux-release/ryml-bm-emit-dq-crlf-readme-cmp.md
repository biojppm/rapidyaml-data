## emit benchmark: dq-crlf-readme

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-crlf-readme-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-crlf-readme-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-crlf-readme

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-crlf-readme-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-crlf-readme-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-readme: MB/s](./ryml-bm-emit-dq-crlf-readme-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-crlf-readme-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-readme: CPU time](./ryml-bm-emit-dq-crlf-readme-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-crlf-readme-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                emit benchmark: dq-crlf-readme                                |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  722.27 |  10.91x |  990.61% |          0.21 |       0.09x |     -90.83% |
| ryml.tree         |  566.23 |   8.55x |  754.99% |          0.27 |       0.12x |     -88.30% |
| fyaml_str_reserve |   43.72 |   0.66x |  -33.99% |          3.55 |       1.51x |      51.49% |
| fyaml_str         |   43.69 |   0.66x |  -34.03% |          3.55 |       1.52x |      51.59% |
| fyaml_ostream     |   43.50 |   0.66x |  -34.31% |          3.57 |       1.52x |      52.23% |
| yamlcpp_          |   66.23 |   1.00x |    0.00% |          2.34 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

